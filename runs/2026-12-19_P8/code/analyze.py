"""Preregistered test of premise E-PowerLawSAR on Caribbean island-bank herpetofauna.

Premise: species number scales with area as S = k * A**z with a single exponent
0 < z <= 1 over the whole range of areas considered.

Outcome data (Gleditsch et al. 2022, Dryad doi:10.5061/dryad.vx0k6djtn, Zenodo 7397158):
  data/Gleditsch_et_al_Caribbean_Bank_Data.csv  (Bank, Geographic_Area in km^2, ...)
  data/Gleditsch_et_al_Caribbean_Herp_SR.csv    (Clade, Bank, Introduced_SR, Native_SR, Total_SR)

Primary analysis (fixed before the data are opened):
  * response: Native_SR of the primary clade, the clade with the most banks having a
    finite Native_SR >= 1 and a finite Geographic_Area > 0 (ties: larger summed Native_SR,
    then alphabetical name);
  * x = ln(area) - mean(ln(area)), y = ln(Native_SR);
  * linear fit y = a + z x (ordinary least squares) gives z and its 95% CI;
  * quadratic fit y = a + b x + c x^2; slope change across the observed range
    D = 2 c (x_max - x_min), with SE 2 (x_max - x_min) se(c) and t reference on n - 3 df.

Decision rule:
  NOT_ESTIMABLE if n < 20 banks or x_max - x_min < ln(100).
  CONTRADICTED  if (two-sided p of c < 0.01 and |D| >= 0.10)
                or the 95% CI of z lies entirely above 1 or entirely at or below 0.
  SUPPORTED     if not contradicted, the 95% CI of z has lower end > 0, z <= 1,
                and the 90% CI of D lies inside (-0.20, 0.20) (equivalence at 5%).
  NOT_SUPPORTED otherwise.
Secondary (reported, not used for the verdict): the same fits for every clade with >= 20 banks.
Uses only the Python standard library.
"""
import csv
import json
import math
import os
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANK_FILE = os.path.join(BASE, "data", "Gleditsch_et_al_Caribbean_Bank_Data.csv")
SR_FILE = os.path.join(BASE, "data", "Gleditsch_et_al_Caribbean_Herp_SR.csv")
OUT_DIR = os.path.join(BASE, "results")
OUT_FILE = os.path.join(OUT_DIR, "verdict.json")

MIN_N = 20
MIN_LOG_RANGE = math.log(100.0)
P_CURV = 0.01
D_MATERIAL = 0.10
D_EQUIV = 0.20


# ---------- small numerical helpers (stdlib only) ----------

def _betacf(a, b, x):
    maxit, eps, fpmin = 300, 3e-14, 1e-300
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    if abs(d) < fpmin:
        d = fpmin
    d = 1.0 / d
    h = d
    for m in range(1, maxit + 1):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        d = fpmin if abs(d) < fpmin else d
        c = 1.0 + aa / c
        c = fpmin if abs(c) < fpmin else c
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        d = fpmin if abs(d) < fpmin else d
        c = 1.0 + aa / c
        c = fpmin if abs(c) < fpmin else c
        d = 1.0 / d
        de = d * c
        h *= de
        if abs(de - 1.0) < eps:
            break
    return h


def betai(a, b, x):
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    lbt = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1.0 - x)
    bt = math.exp(lbt)
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def t_two_sided_p(t, df):
    return betai(0.5 * df, 0.5, df / (df + t * t))


def t_quantile(prob, df):
    """Upper quantile q with P(T > q) = 1 - prob, for prob in (0.5, 1), by bisection."""
    target = 2.0 * (1.0 - prob)
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if t_two_sided_p(mid, df) > target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def solve(mat, vec):
    n = len(vec)
    m = [row[:] + [vec[i]] for i, row in enumerate(mat)]
    for col in range(n):
        piv = max(range(col, n), key=lambda r: abs(m[r][col]))
        m[col], m[piv] = m[piv], m[col]
        if abs(m[col][col]) < 1e-12:
            raise ValueError("singular design")
        for r in range(n):
            if r != col:
                f = m[r][col] / m[col][col]
                for k in range(col, n + 1):
                    m[r][k] -= f * m[col][k]
    return [m[i][n] / m[i][i] for i in range(n)]


def inverse(mat):
    n = len(mat)
    cols = []
    for j in range(n):
        e = [1.0 if i == j else 0.0 for i in range(n)]
        cols.append(solve(mat, e))
    return [[cols[j][i] for j in range(n)] for i in range(n)]


def ols(rows, y):
    p = len(rows[0])
    xtx = [[sum(r[i] * r[j] for r in rows) for j in range(p)] for i in range(p)]
    xty = [sum(r[i] * yy for r, yy in zip(rows, y)) for i in range(p)]
    beta = solve(xtx, xty)
    resid = [yy - sum(b * v for b, v in zip(beta, r)) for r, yy in zip(rows, y)]
    df = len(y) - p
    s2 = sum(e * e for e in resid) / df
    inv = inverse(xtx)
    se = [math.sqrt(s2 * inv[i][i]) for i in range(p)]
    return beta, se, df


# ---------- data ----------

def num(s):
    try:
        v = float(str(s).strip())
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def load():
    areas = {}
    with open(BANK_FILE, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            a = num(row.get("Geographic_Area"))
            bank = (row.get("Bank") or "").strip()
            if bank and a is not None and a > 0:
                areas[bank] = a
    by_clade = {}
    with open(SR_FILE, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            clade = (row.get("Clade") or "").strip()
            bank = (row.get("Bank") or "").strip()
            s = num(row.get("Native_SR"))
            if clade and bank in areas and s is not None and s >= 1:
                by_clade.setdefault(clade, {})[bank] = s
    return areas, by_clade


def fit(points):
    n = len(points)
    lx = [math.log(a) for a, _ in points]
    mx = sum(lx) / n
    x = [v - mx for v in lx]
    y = [math.log(s) for _, s in points]
    out = {"n": n, "ln_area_range": max(x) - min(x),
           "area_min_km2": min(a for a, _ in points), "area_max_km2": max(a for a, _ in points)}
    if n < 5:
        return out
    b1, se1, df1 = ols([[1.0, v] for v in x], y)
    q1 = t_quantile(0.975, df1)
    out.update({"z": b1[1], "z_se": se1[1], "z_ci95": [b1[1] - q1 * se1[1], b1[1] + q1 * se1[1]],
                "k": math.exp(b1[0] - b1[1] * mx)})
    b2, se2, df2 = ols([[1.0, v, v * v] for v in x], y)
    rng = max(x) - min(x)
    d = 2.0 * b2[2] * rng
    d_se = 2.0 * rng * se2[2]
    q90 = t_quantile(0.95, df2)
    out.update({"quad_c": b2[2], "quad_c_se": se2[2],
                "quad_c_p": t_two_sided_p(b2[2] / se2[2], df2) if se2[2] > 0 else 0.0,
                "slope_change_D": d, "slope_change_ci90": [d - q90 * d_se, d + q90 * d_se],
                "slope_at_min_area": b2[1] + 2 * b2[2] * min(x),
                "slope_at_max_area": b2[1] + 2 * b2[2] * max(x)})
    return out


def decide(r):
    if r["n"] < MIN_N or r["ln_area_range"] < MIN_LOG_RANGE or "z" not in r:
        return "NOT_ESTIMABLE", "too few banks or too narrow an area range"
    lo, hi = r["z_ci95"]
    if r["quad_c_p"] < P_CURV and abs(r["slope_change_D"]) >= D_MATERIAL:
        return "CONTRADICTED", "significant and material curvature of ln S against ln A"
    if lo > 1.0 or hi <= 0.0:
        return "CONTRADICTED", "exponent z outside (0, 1]"
    dlo, dhi = r["slope_change_ci90"]
    if lo > 0.0 and r["z"] <= 1.0 and dlo > -D_EQUIV and dhi < D_EQUIV:
        return "SUPPORTED", "z in (0, 1] and slope change shown smaller than 0.20"
    return "NOT_SUPPORTED", "neither contradicted nor shown equivalent to a single exponent"


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    try:
        areas, by_clade = load()
    except (OSError, csv.Error) as exc:
        res = {"verdict": "NOT_ESTIMABLE", "reason": "could not read inputs: %s" % type(exc).__name__}
        with open(OUT_FILE, "w") as f:
            json.dump(res, f, indent=1, sort_keys=True)
        return 0
    if not by_clade:
        res = {"verdict": "NOT_ESTIMABLE", "reason": "no usable clade rows", "n_banks_with_area": len(areas)}
    else:
        primary = sorted(by_clade, key=lambda c: (-len(by_clade[c]), -sum(by_clade[c].values()), c))[0]
        pts = [(areas[b], s) for b, s in sorted(by_clade[primary].items())]
        r = fit(pts)
        verdict, reason = decide(r)
        secondary = {}
        for c in sorted(by_clade):
            if len(by_clade[c]) >= MIN_N:
                fr = fit([(areas[b], s) for b, s in sorted(by_clade[c].items())])
                fr["verdict_if_primary"] = decide(fr)[0]
                secondary[c] = fr
        res = {"verdict": verdict, "reason": reason, "premise": "E-PowerLawSAR",
               "primary_clade": primary, "primary": r, "secondary_by_clade": secondary,
               "n_banks_with_area": len(areas)}
    res = json.loads(json.dumps(res), parse_float=lambda s: round(float(s), 10))
    with open(OUT_FILE, "w") as f:
        json.dump(res, f, indent=1, sort_keys=True)
    print(res["verdict"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
