"""Pre-registered test of premise M-ConstantInputRate (one-pool soil carbon model).

Outcome data: SOC_content_data.csv of Zenodo record 15609417 (Sail et al. 2025, Belgian
long-term experiment "Longs Tours", topsoil SOC content 1959-2021, semicolon separated;
columns documented in the record's Metadata.csv: Trial_ID; Year; N_fert_period; Plot_ID;
Column; Row; Treatment_ID; Factor1; Factor2; Factor3; OC_content).

Under the premise, a treatment whose management is unchanged follows
    C_t = Cs + D * r^(t - t0),   r = 1 - k in [0, 1),
with one constant steady state Cs = I/k. The alternative lets the steady state shift once at a
year tau (a change in I or k), keeping the same r and a continuous trajectory:
    C_t = Cs1 + D r^(t-t0)                                   for t <= tau
    C_t = Cs2 (1 - r^(t-tau)) + Cs1 r^(t-tau) + D r^(t-t0)   for t >  tau.
Both are fitted by least squares (grid over r and tau, OLS for the linear parameters) to the
yearly mean OC_content of each constant-management treatment (RE, RR, RR+CC, CM; the pig-slurry
treatments started in 1980/1993 and are excluded by design). dBIC = BIC(one-pool) - BIC(shift).

Decision rule (fixed in advance):
  eligible treatment: >= 8 distinct sampling years;  fewer than 3 eligible -> NOT_ESTIMABLE
  CONTRADICTED   if dBIC > 10 in at least half of the eligible treatments
  SUPPORTED      if dBIC > 10 in none of them and dBIC <= 2 in at least 75% of them
  NOT_SUPPORTED  otherwise
Standard library only. Writes results/verdict.json.
"""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "SOC_content_data.csv"
OUT = ROOT / "results" / "verdict.json"

TREATMENTS = ["RE", "RR", "RR+CC", "CM"]
MIN_YEARS = 8
STRONG = 10.0
WEAK = 2.0
R_GRID = [i / 200.0 for i in range(0, 200)]  # r = 1 - k in [0, 0.995]
MIN_SIDE = 3  # sampling years required on each side of tau


def parse_number(s):
    s = s.strip().strip('"')
    if s == "" or s.upper() in ("NA", "NAN", "NULL", "-"):
        return None
    try:
        return float(s.replace(",", "."))
    except ValueError:
        return None


def read_series(path):
    text = path.read_text(encoding="utf-8-sig")
    lines = [ln for ln in text.splitlines() if ln.strip()]
    header = lines[0]
    delim = ";" if header.count(";") >= header.count(",") else ","
    cols = [c.strip().strip('"') for c in header.split(delim)]
    iy, it, io = cols.index("Year"), cols.index("Treatment_ID"), cols.index("OC_content")
    acc = {}
    for ln in lines[1:]:
        f = ln.split(delim)
        if len(f) <= max(iy, it, io):
            continue
        year = parse_number(f[iy])
        oc = parse_number(f[io])
        trt = f[it].strip().strip('"')
        if year is None or oc is None:
            continue
        acc.setdefault(trt, {}).setdefault(int(round(year)), []).append(oc)
    series = {}
    for trt, by_year in acc.items():
        ys = sorted(by_year)
        series[trt] = (ys, [sum(by_year[y]) / len(by_year[y]) for y in ys])
    return series


def ols_rss(X, y):
    """Residual sum of squares of least squares y ~ X (columns), via normal equations."""
    p = len(X)
    n = len(y)
    A = [[sum(X[a][i] * X[b][i] for i in range(n)) for b in range(p)] for a in range(p)]
    v = [sum(X[a][i] * y[i] for i in range(n)) for a in range(p)]
    scale = max(1.0, max(A[a][a] for a in range(p)))
    for a in range(p):
        A[a][a] += 1e-10 * scale
    # Gaussian elimination with partial pivoting
    M = [A[a][:] + [v[a]] for a in range(p)]
    for c in range(p):
        piv = max(range(c, p), key=lambda r: abs(M[r][c]))
        M[c], M[piv] = M[piv], M[c]
        if abs(M[c][c]) < 1e-300:
            continue
        for r in range(c + 1, p):
            f = M[r][c] / M[c][c]
            for k in range(c, p + 1):
                M[r][k] -= f * M[c][k]
    beta = [0.0] * p
    for c in range(p - 1, -1, -1):
        if abs(M[c][c]) < 1e-300:
            beta[c] = 0.0
            continue
        beta[c] = (M[c][p] - sum(M[c][k] * beta[k] for k in range(c + 1, p))) / M[c][c]
    return sum((y[i] - sum(beta[a] * X[a][i] for a in range(p))) ** 2 for i in range(n))


def fit_one_pool(t, y):
    t0 = t[0]
    best = None
    for r in R_GRID:
        X = [[1.0] * len(t), [r ** (ti - t0) for ti in t]]
        rss = ols_rss(X, y)
        if best is None or rss < best[0]:
            best = (rss, r)
    return best


def fit_shift(t, y):
    t0 = t[0]
    best = None
    for j in range(MIN_SIDE - 1, len(t) - MIN_SIDE):
        tau = t[j]
        for r in R_GRID:
            c1, c2, d = [], [], []
            for ti in t:
                d.append(r ** (ti - t0))
                if ti <= tau:
                    c1.append(1.0)
                    c2.append(0.0)
                else:
                    q = r ** (ti - tau)
                    c1.append(q)
                    c2.append(1.0 - q)
            rss = ols_rss([c1, c2, d], y)
            if best is None or rss < best[0]:
                best = (rss, r, tau)
    return best


def bic(rss, n, p):
    return n * math.log(max(rss, 1e-12) / n) + p * math.log(n)


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    result = {"premise": "M-ConstantInputRate", "rule": {
        "strong": STRONG, "weak": WEAK, "min_years": MIN_YEARS, "treatments": TREATMENTS}}
    try:
        series = read_series(DATA)
    except Exception as e:  # unreadable outcome file
        result.update({"verdict": "NOT_ESTIMABLE", "reason": "could not read data: %s" % e})
        OUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
        return 0
    per = {}
    for trt in TREATMENTS:
        if trt not in series or len(series[trt][0]) < MIN_YEARS:
            continue
        t, y = series[trt]
        n = len(t)
        rss1, r1 = fit_one_pool(t, y)
        rss2, r2, tau = fit_shift(t, y)
        rss2 = min(rss2, rss1)  # the shift model nests the one-pool model
        d = bic(rss1, n, 3) - bic(rss2, n, 5)
        per[trt] = {"n_years": n, "first_year": t[0], "last_year": t[-1],
                    "one_pool": {"rss": round(rss1, 6), "r": r1},
                    "shift": {"rss": round(rss2, 6), "r": r2, "tau": tau},
                    "dBIC": round(d, 4)}
    m = len(per)
    result["per_treatment"] = per
    result["n_eligible"] = m
    if m < 3:
        result["verdict"] = "NOT_ESTIMABLE"
    else:
        strong = sum(1 for v in per.values() if v["dBIC"] > STRONG)
        weak = sum(1 for v in per.values() if v["dBIC"] <= WEAK)
        result["n_strong_shift"] = strong
        result["n_no_shift"] = weak
        if 2 * strong >= m:
            result["verdict"] = "CONTRADICTED"
        elif strong == 0 and 4 * weak >= 3 * m:
            result["verdict"] = "SUPPORTED"
        else:
            result["verdict"] = "NOT_SUPPORTED"
    OUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(result["verdict"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
