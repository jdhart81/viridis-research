"""Pre-registered test of premise E-PowerLawSAR on the Galapagos plant species-area data.

Reads data/gala.csv (columns Species and Area, matched case-insensitively), fits
ln S = c + z ln A and ln S = c + b1 ln A + b2 (ln A)^2 by least squares, and writes
results/verdict.json. Standard library only. Decision rule: see PLAN.md.
"""
import csv
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data", "gala.csv")
OUT = os.path.join(ROOT, "results", "verdict.json")

MIN_N = 10
MIN_LOG_RANGE = math.log(100.0)
SE_MULT = 2.0
DAIC_CURVED = 4.0
DAIC_FLAT = 2.0
SLOPE_GAP = 0.15


def solve(a, b):
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(m[r][c]))
        if abs(m[p][c]) < 1e-12:
            raise ValueError("singular")
        m[c], m[p] = m[p], m[c]
        for r in range(n):
            if r != c:
                f = m[r][c] / m[c][c]
                for k in range(c, n + 1):
                    m[r][k] -= f * m[c][k]
    return [m[i][n] / m[i][i] for i in range(n)]


def ols(cols, y):
    p = len(cols)
    xtx = [[sum(ci * cj for ci, cj in zip(cols[i], cols[j])) for j in range(p)] for i in range(p)]
    xty = [sum(ci * yi for ci, yi in zip(cols[i], y)) for i in range(p)]
    beta = solve(xtx, xty)
    fit = [sum(beta[i] * cols[i][r] for i in range(p)) for r in range(len(y))]
    rss = sum((yi - fi) ** 2 for yi, fi in zip(y, fit))
    return beta, rss, xtx


def percentile(v, q):
    s = sorted(v)
    pos = q * (len(s) - 1)
    lo = int(math.floor(pos))
    hi = min(lo + 1, len(s) - 1)
    return s[lo] + (s[hi] - s[lo]) * (pos - lo)


def read_rows(path):
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        names = {(k or "").strip().strip('"').lower(): k for k in reader.fieldnames or []}
        if "species" not in names or "area" not in names:
            return None
        rows = []
        for r in reader:
            try:
                s = float(r[names["species"]])
                a = float(r[names["area"]])
            except (TypeError, ValueError):
                continue
            if s > 0 and a > 0 and math.isfinite(s) and math.isfinite(a):
                rows.append((a, s))
        return rows


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    out = {"premise": "E-PowerLawSAR", "plan": "P29-GalapagosPowerSAR"}
    rows = read_rows(DATA) if os.path.exists(DATA) else None
    if rows is None:
        out.update(verdict="NOT_ESTIMABLE", reason="missing file or Species/Area columns")
        return finish(out)
    x = [math.log(a) for a, _ in rows]
    y = [math.log(s) for _, s in rows]
    n = len(x)
    out["n"] = n
    if n < MIN_N or (max(x) - min(x)) < MIN_LOG_RANGE:
        out.update(verdict="NOT_ESTIMABLE", reason="fewer than 10 usable islands or under 2 decades of area")
        return finish(out)
    ones = [1.0] * n
    (c, z), rss1, xtx = ols([ones, x], y)
    sigma2 = rss1 / (n - 2)
    det = xtx[0][0] * xtx[1][1] - xtx[0][1] * xtx[1][0]
    se_z = math.sqrt(sigma2 * xtx[0][0] / det)
    (c2, b1, b2), rss2, _ = ols([ones, x, [xi * xi for xi in x]], y)
    aic1 = n * math.log(rss1 / n) + 2 * 2
    aic2 = n * math.log(rss2 / n) + 2 * 3
    daic = aic1 - aic2
    x10, x90 = percentile(x, 0.10), percentile(x, 0.90)
    s10, s90 = b1 + 2 * b2 * x10, b1 + 2 * b2 * x90
    gap = abs(s90 - s10)
    z_lo, z_hi = z - SE_MULT * se_z, z + SE_MULT * se_z
    curved = daic >= DAIC_CURVED and gap >= SLOPE_GAP
    if z_hi <= 0 or z_lo > 1 or curved:
        verdict = "CONTRADICTED"
    elif z_lo > 0 and z_hi <= 1 and daic < DAIC_FLAT:
        verdict = "SUPPORTED"
    else:
        verdict = "NOT_SUPPORTED"
    out.update(
        verdict=verdict,
        z=round(z, 6), se_z=round(se_z, 6), z_lo=round(z_lo, 6), z_hi=round(z_hi, 6),
        intercept_lnk=round(c, 6), quad_b1=round(b1, 6), quad_b2=round(b2, 6),
        delta_aic_linear_minus_quadratic=round(daic, 6),
        local_slope_p10=round(s10, 6), local_slope_p90=round(s90, 6), slope_gap=round(gap, 6),
        curved=curved,
    )
    return finish(out)


def finish(out):
    with open(OUT, "w") as f:
        json.dump(out, f, indent=2, sort_keys=True)
    print(out["verdict"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
