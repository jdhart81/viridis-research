"""Pre-registered test of premise M-IndependentRoutes on underpass detection histories.

Premise: alternative corridor routes between two patches fail independently, so the probability
that at least one succeeds is 1 - prod(1 - q_i).

Outcome data: weekly detection histories (1 detected, 0 not, '-' missing) of 13 taxa in 5 road
underpasses at Port Macquarie and 7 at Grafton, NSW (Goldingay et al., Zenodo record 6622285).
Underpasses along one road are alternative routes between the same forest blocks. A route
"succeeds" in a week if the species was detected passing through it.

For every species file and every pair of underpasses, the weeks in which both were monitored
form a 2x2 table. Independence is tested with a two-sided Fisher exact test, with
Benjamini-Hochberg control at q = 0.05 across all eligible pairs, and the effect size is the
phi coefficient. The decision rule is in DECISION below and in PLAN.md.

Run from the folder holding data/ and results/. Uses the Python standard library only.
"""

import json
import math
import re
import sys
from pathlib import Path

# Fixed before any outcome file was opened.
LOCATIONS = {
    # weeks recorded, expected number of sites (underpasses + forest), underpasses
    "Port": {"weeks": 165, "sites": 11, "underpasses": 5},
    "Grafton": {"weeks": 201, "sites": 13, "underpasses": 7},
}
MIN_JOINT_WEEKS = 30
MIN_RATE, MAX_RATE = 0.05, 0.95
BH_Q = 0.05
MIN_PAIRS = 8
DECISION = {
    "contradicted_min_sig_fraction": 0.25,
    "supported_max_sig_fraction": 0.10,
    "phi_threshold": 0.10,
}
STATUS = {"0": 0, "1": 1, "-": None, "NA": None, "na": None, ".": None}


def base_dir():
    cwd = Path.cwd()
    if (cwd / "data").is_dir():
        return cwd
    return Path(__file__).resolve().parent.parent


def tokenize(text):
    rows = []
    for line in text.splitlines():
        toks = [t for t in re.split(r"[\s,;]+", line.strip()) if t != ""]
        out = []
        for t in toks:
            t = t.strip('"').strip("'")
            # a concatenated history such as 0010-1...
            if len(t) > 3 and re.fullmatch(r"[01\-]+", t):
                out.extend(list(t))
            elif t != "":
                out.append(t)
        if out:
            rows.append(out)
    return rows


def is_status(t):
    return t in STATUS


def site_kind(label):
    s = label.strip().lower()
    if re.match(r"^u\s*\d+", s) or "underpass" in s:
        return "U"
    if re.match(r"^f\s*\d+", s) or "forest" in s:
        return "F"
    return None


def parse_wide(rows, weeks):
    """Rows are sites; each holds at least `weeks` status tokens in one run."""
    sites = []
    for toks in rows:
        best = (0, 0)  # (length, end index)
        run = 0
        for k, t in enumerate(toks):
            run = run + 1 if is_status(t) else 0
            if run > best[0]:
                best = (run, k + 1)
        if best[0] >= weeks:
            end = best[1]
            hist = [STATUS[t] for t in toks[end - weeks:end]]
            label = " ".join(t for t in toks[:end - best[0]] if not is_status(t))
            sites.append((label, hist))
    return sites


def parse_long(rows):
    """Rows are weeks; the last k tokens of each row are the k sites."""
    counts = {}
    trailing = []
    for toks in rows:
        run = 0
        for t in reversed(toks):
            if is_status(t):
                run += 1
            else:
                break
        trailing.append(run)
        if run > 0:
            counts[run] = counts.get(run, 0) + 1
    if not counts:
        return []
    # the most common trailing run; a week index of 0 or 1 may add one, so take the mode
    k = max(counts, key=lambda c: (counts[c], -c))
    week_rows = [toks for toks, run in zip(rows, trailing) if run >= k]
    if len(week_rows) < 50 or k < 2:
        return []
    labels = [""] * k
    for toks in rows:
        if len(toks) >= k and not any(is_status(t) for t in toks[-k:]):
            labels = toks[-k:]
            break
    return [(labels[j], [STATUS[toks[len(toks) - k + j]] for toks in week_rows])
            for j in range(k)]


def underpass_histories(path, loc):
    info = LOCATIONS[loc]
    text = path.read_bytes().decode("utf-8", errors="replace")
    rows = tokenize(text)
    sites = parse_wide(rows, info["weeks"])
    layout = "wide"
    if len(sites) < 2:
        sites = parse_long(rows)
        layout = "long"
    if len(sites) < 2:
        return None, "unparsed"
    kinds = [site_kind(lbl) for lbl, _ in sites]
    if any(k == "U" for k in kinds):
        ups = [(lbl, h) for (lbl, h), k in zip(sites, kinds) if k == "U"]
        how = layout + ", labelled"
    elif len(sites) == info["sites"]:
        ups = sites[:info["underpasses"]]
        how = layout + ", first %d sites" % info["underpasses"]
    else:
        return None, "%s, %d sites and no U/F labels" % (layout, len(sites))
    return ups, how


def fisher_two_sided(a, b, c, d):
    n = a + b + c + d
    r1, c1 = a + b, a + c
    lo, hi = max(0, r1 + c1 - n), min(r1, c1)
    denom = math.comb(n, c1)

    def p(x):
        return math.comb(r1, x) * math.comb(n - r1, c1 - x) / denom

    pobs = p(a)
    return min(1.0, sum(p(x) for x in range(lo, hi + 1) if p(x) <= pobs * (1 + 1e-7)))


def bh(pvals, q):
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    kmax = 0
    for rank, i in enumerate(order, start=1):
        if pvals[i] <= q * rank / m:
            kmax = rank
    sig = [False] * m
    for rank, i in enumerate(order, start=1):
        if rank <= kmax:
            sig[i] = True
    return sig


def main():
    base = base_dir()
    data = base / "data"
    results = base / "results"
    results.mkdir(exist_ok=True)
    files = sorted(p for p in data.glob("*.txt") if not p.name.lower().startswith("readme"))
    file_log, pairs = [], []
    for path in files:
        loc = next((l for l in LOCATIONS if ("_" + l + "_") in path.name), None)
        if loc is None:
            file_log.append({"file": path.name, "status": "no location in name"})
            continue
        ups, how = underpass_histories(path, loc)
        file_log.append({"file": path.name, "status": how,
                         "underpasses": 0 if ups is None else len(ups)})
        if ups is None:
            continue
        for i in range(len(ups)):
            for j in range(i + 1, len(ups)):
                hi_, hj = ups[i][1], ups[j][1]
                joint = [(x, y) for x, y in zip(hi_, hj) if x is not None and y is not None]
                n = len(joint)
                if n < MIN_JOINT_WEEKS:
                    continue
                a = sum(1 for x, y in joint if x == 1 and y == 1)
                b = sum(1 for x, y in joint if x == 1 and y == 0)
                c = sum(1 for x, y in joint if x == 0 and y == 1)
                d = n - a - b - c
                pi, pj = (a + b) / n, (a + c) / n
                if not (MIN_RATE <= pi <= MAX_RATE and MIN_RATE <= pj <= MAX_RATE):
                    continue
                phi = (a * d - b * c) / math.sqrt((a + b) * (c + d) * (a + c) * (b + d))
                observed = 1 - d / n
                predicted = 1 - (1 - pi) * (1 - pj)
                pairs.append({"file": path.name, "pair": [i, j], "n": n,
                              "table": [a, b, c, d], "phi": phi,
                              "p_at_least_one_observed": observed,
                              "p_at_least_one_independent": predicted,
                              "p_value": fisher_two_sided(a, b, c, d)})
    out = {"premise": "M-IndependentRoutes", "files": file_log, "eligible_pairs": len(pairs),
           "decision_rule": DECISION, "min_pairs": MIN_PAIRS, "bh_q": BH_Q}
    if len(pairs) < MIN_PAIRS:
        out["verdict"] = "NOT_ESTIMABLE"
        out["reason"] = "fewer than %d eligible underpass pairs" % MIN_PAIRS
    else:
        sig = bh([p["p_value"] for p in pairs], BH_Q)
        for p, s in zip(pairs, sig):
            p["significant_bh"] = s
        frac = sum(sig) / len(pairs)
        wphi = sum(p["n"] * p["phi"] for p in pairs) / sum(p["n"] for p in pairs)
        errs = sorted(abs(p["p_at_least_one_observed"] - p["p_at_least_one_independent"])
                      for p in pairs)
        out.update({"significant_fraction": frac, "weighted_mean_phi": wphi,
                    "median_abs_error_parallel_formula": errs[len(errs) // 2]})
        t = DECISION["phi_threshold"]
        if frac >= DECISION["contradicted_min_sig_fraction"] and abs(wphi) >= t:
            out["verdict"] = "CONTRADICTED"
        elif frac <= DECISION["supported_max_sig_fraction"] and abs(wphi) < t:
            out["verdict"] = "SUPPORTED"
        else:
            out["verdict"] = "NOT_SUPPORTED"
    out["pairs"] = pairs
    (results / "verdict.json").write_text(json.dumps(out, indent=1, sort_keys=True))
    print(out["verdict"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
