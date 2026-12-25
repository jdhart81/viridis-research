"""Pre-registered test of premise M-Nucleation on planted tree islands (Costa Rica).

Reads data/tree_recruits-2007-2013.csv (Zahawi, Holl et al.; Zenodo 4731126), counts live
woody recruits in island-treatment quadrats per site and island size in the first and last
surveyed year, and compares the per-capita net change of the recruit pool between large
(12x12 m) and small (4x4 m) islands within each site. Writes results/verdict.json.
Standard library only. Run from the package root: python code/test_nucleation.py

Second registration. Changes from P12-NucleationIslandSize, all listed in the plan: the treatment
column may be headed Treat or Trt; edge-buffer rows (FQ = LTB) are dropped; CONTRADICTED now needs a
significant result in the opposite direction.
"""
import csv
import io
import itertools
import json
import math
import os
import re
import sys

DATA = os.path.join("data", "tree_recruits-2007-2013.csv")
OUT = os.path.join("results", "verdict.json")
ALIVE = {"n", "1", "c", "tpm"}
MIN_SITES = 6
TREAT_NAMES = ("treat", "trt")
ALPHA = 0.05


def norm(s):
    return re.sub(r"[^a-z0-9#/]", "", (s or "").strip().lower())


def read_rows(path):
    with open(path, "rb") as fh:
        raw = fh.read()
    for enc in ("utf-8-sig", "latin-1"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    sample = text[:5000]
    try:
        dialect = csv.Sniffer().sniff(sample, delimiters=",;\t")
    except csv.Error:
        dialect = csv.excel
    return list(csv.reader(io.StringIO(text), dialect))


def find_header(rows):
    for i, row in enumerate(rows[:50]):
        keys = [norm(c) for c in row]
        if {"site", "isz", "fq"} <= set(keys) and sum(k in TREAT_NAMES for k in keys) == 1:
            return i
    return None


def wilcoxon_one_sided_greater(diffs):
    """Exact one-sided Wilcoxon signed-rank p-value for H1: median > 0 (zeros dropped)."""
    d = [x for x in diffs if x != 0]
    n = len(d)
    if n == 0:
        return 1.0
    absd = sorted((abs(x), i) for i, x in enumerate(d))
    ranks = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and absd[j + 1][0] == absd[i][0]:
            j += 1
        r = (i + j) / 2 + 1
        for k in range(i, j + 1):
            ranks[absd[k][1]] = r
        i = j + 1
    w_obs = sum(r for r, x in zip(ranks, d) if x > 0)
    count = 0
    total = 0
    for signs in itertools.product((0, 1), repeat=n):
        w = sum(r for r, s in zip(ranks, signs) if s)
        total += 1
        if w >= w_obs - 1e-12:
            count += 1
    return count / total


def median(xs):
    s = sorted(xs)
    m = len(s)
    if m == 0:
        return float("nan")
    return s[m // 2] if m % 2 else (s[m // 2 - 1] + s[m // 2]) / 2


def main():
    os.makedirs("results", exist_ok=True)
    out = {"verdict": "NOT_ESTIMABLE", "premise": "M-Nucleation", "notes": []}
    if not os.path.exists(DATA):
        out["notes"].append("outcome file missing")
        return write(out)
    rows = read_rows(DATA)
    h = find_header(rows)
    if h is None:
        out["notes"].append("no header row with Site, Treat or Trt, Isz and FQ")
        return write(out)
    keys = [norm(c) for c in rows[h]]
    ci = {k: keys.index(k) for k in ("site", "isz", "fq")}
    ci["treat"] = next(j for j, k in enumerate(keys) if k in TREAT_NAMES)
    years = {}
    for j, k in enumerate(keys):
        m = re.fullmatch(r"surv(\d{2})", k)
        if m:
            years[int(m.group(1))] = j
    if len(years) < 2:
        out["notes"].append("fewer than two survival-year columns")
        return write(out)
    y0, y1 = min(years), max(years)
    out["first_year"], out["last_year"] = 2000 + y0, 2000 + y1
    counts = {}  # (site, size) -> [alive_first, alive_last]
    for row in rows[h + 1:]:
        if len(row) <= max(max(ci.values()), max(years.values())):
            continue
        if norm(row[ci["treat"]]) != "i":
            continue
        if norm(row[ci["fq"]]) == "ltb":
            continue
        size = norm(row[ci["isz"]]).upper()
        if size not in ("S", "M", "L"):
            continue
        site = row[ci["site"]].strip()
        if not site:
            continue
        c = counts.setdefault((site, size), [0, 0])
        if norm(row[years[y0]]) in ALIVE:
            c[0] += 1
        if norm(row[years[y1]]) in ALIVE:
            c[1] += 1
    growth = {k: math.log((v[1] + 0.5) / (v[0] + 0.5)) for k, v in counts.items()}
    sites = sorted({s for s, _ in counts})
    paired = [s for s in sites if (s, "S") in growth and (s, "L") in growth]
    diffs = [growth[(s, "L")] - growth[(s, "S")] for s in paired]
    out["counts"] = {f"{s}|{z}": counts[(s, z)] for (s, z) in sorted(counts)}
    out["n_sites_paired"] = len(paired)
    out["log_growth_by_size_median"] = {
        z: median([growth[(s, z)] for s in sites if (s, z) in growth]) for z in ("S", "M", "L")}
    out["paired_diff_L_minus_S"] = dict(zip(paired, diffs))
    if len(paired) < MIN_SITES:
        out["notes"].append(f"only {len(paired)} sites with both small and large islands")
        return write(out)
    med = median(diffs)
    p = wilcoxon_one_sided_greater(diffs)
    out["median_diff_L_minus_S"] = med
    p_less = wilcoxon_one_sided_greater([-x for x in diffs])
    out["wilcoxon_p_one_sided"] = p
    out["wilcoxon_p_opposite"] = p_less
    if med > 0 and p < ALPHA:
        out["verdict"] = "SUPPORTED"
    elif med < 0 and p_less < ALPHA:
        out["verdict"] = "CONTRADICTED"
    else:
        out["verdict"] = "NOT_SUPPORTED"
    return write(out)


def write(out):
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True)
    print(out["verdict"])


if __name__ == "__main__":
    sys.exit(main())
