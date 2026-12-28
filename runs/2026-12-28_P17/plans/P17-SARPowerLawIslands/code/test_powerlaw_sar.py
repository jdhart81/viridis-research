"""Pre-registered test of premise E-PowerLawSAR on the Gooriah et al. (2021) island datasets.

Standard library only. Run from the plan root (the folder holding code/ and data/):
    python3 code/test_powerlaw_sar.py
Reads data/gooriah2021/<study>.csv (columns island, area, species) and writes
results/verdict.json and results/per_dataset.csv.

Per dataset (islands with area > 0 and species > 0, at least MIN_ISLANDS of them):
  M1  log S = a + z log A                         (the power law, single exponent)
  M2  log S = a + z log A + c (log A)^2           (curvature)
  M3  continuous two-segment fit in log A, breakpoint on a grid of observed log A
      values leaving at least 3 islands on each side (small-island effect / saturation)
A dataset DEPARTS from the premise if min(AICc(M2), AICc(M3)) < AICc(M1) - DELTA_AICC,
or if the M1 exponent's 95% interval lies wholly outside (0, 1].
Verdict over usable datasets m:
  m < MIN_DATASETS                      -> NOT_ESTIMABLE
  departing fraction >= CONTRA_FRAC     -> CONTRADICTED
  departing fraction <= SUPPORT_FRAC    -> SUPPORTED
  otherwise                             -> NOT_SUPPORTED
"""
import csv
import json
import math
import os
import sys

STUDIES = [
    "Andrade_2002", "As_1984", "Barun_2010", "Bell_2017", "Borges_2016", "Choi_2011",
    "Dasilva_2019", "Davidar_2001", "Devy_1998", "Dueser_1979", "Evans_2016",
    "Hatteland_2008", "Jonsson_2011", "Karger_2014", "Kotze_2000", "Macdonald_2018",
    "Pereira_2017", "Perillo_2017", "Pierce_2003", "Puspitasari_2016",
    "Rangasamy_frogs_2014", "Rangasamy_lizards_2014", "Rocamora_2003", "Schilthuizen_2013",
    "Schrader_2019", "Surendran_Vasudevan_2015_frogs", "Surendran_Vasudevan_2015_lizards",
    "Theurkauf_2017", "Usher_1986", "Waqasakiti_2018", "Werden_2012",
    "Werner_Zalewski_2006", "Xu_2017", "Zagar_2013",
]
MIN_ISLANDS = 8
MIN_DATASETS = 10
DELTA_AICC = 4.0
CONTRA_FRAC = 0.5
SUPPORT_FRAC = 0.2
T975 = {6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 12: 2.179, 15: 2.131,
        20: 2.086, 30: 2.042, 60: 2.000}


def t975(df):
    keys = sorted(T975)
    for k in keys:
        if df <= k:
            return T975[k]
    return 1.96


def solve(a, b):
    """Gaussian elimination with partial pivoting; returns None if singular."""
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(m[r][c]))
        if abs(m[p][c]) < 1e-12:
            return None
        m[c], m[p] = m[p], m[c]
        for r in range(n):
            if r != c:
                f = m[r][c] / m[c][c]
                for k in range(c, n + 1):
                    m[r][k] -= f * m[c][k]
    return [m[i][n] / m[i][i] for i in range(n)]


def ols(xs, y):
    """xs: list of design rows. Returns (coef, rss, xtx) or None."""
    p = len(xs[0])
    xtx = [[sum(r[i] * r[j] for r in xs) for j in range(p)] for i in range(p)]
    xty = [sum(r[i] * yy for r, yy in zip(xs, y)) for i in range(p)]
    coef = solve(xtx, xty)
    if coef is None:
        return None
    rss = sum((yy - sum(c * v for c, v in zip(coef, r))) ** 2 for r, yy in zip(xs, y))
    return coef, rss, xtx


def aicc(rss, n, k):
    """Gaussian AICc; k counts mean parameters plus the variance."""
    rss = max(rss, 1e-12 * n)
    aic = n * math.log(rss / n) + 2 * k
    return aic + 2 * k * (k + 1) / (n - k - 1) if n - k - 1 > 0 else float("inf")


def analyse(x, y):
    n = len(x)
    f1 = ols([[1.0, xi] for xi in x], y)
    if f1 is None:
        return None
    (a, z), rss1, xtx = f1
    sxx = xtx[1][1] - xtx[0][1] ** 2 / n
    se_z = math.sqrt(rss1 / (n - 2) / sxx) if sxx > 0 else float("inf")
    lo, hi = z - t975(n - 2) * se_z, z + t975(n - 2) * se_z
    a1 = aicc(rss1, n, 3)
    f2 = ols([[1.0, xi, xi * xi] for xi in x], y)
    a2 = aicc(f2[1], n, 4) if f2 else float("inf")
    a3 = float("inf")
    xsorted = sorted(x)
    for b in sorted(set(xsorted[2:n - 3])):
        if sum(1 for xi in x if xi <= b) < 3 or sum(1 for xi in x if xi > b) < 3:
            continue
        f3 = ols([[1.0, xi, max(0.0, xi - b)] for xi in x], y)
        if f3:
            a3 = min(a3, aicc(f3[1], n, 5))
    curved = min(a2, a3) < a1 - DELTA_AICC
    z_out = hi <= 0 or lo > 1
    return {"n": n, "z": z, "z_lo": lo, "z_hi": hi, "aicc_power": a1,
            "aicc_quadratic": a2, "aicc_breakpoint": a3,
            "curved": curved, "z_outside_0_1": z_out, "departs": curved or z_out}


def main():
    root = os.getcwd()
    rows, n_zero = [], 0
    for s in STUDIES:
        path = os.path.join(root, "data", "gooriah2021", s + ".csv")
        if not os.path.exists(path):
            rows.append({"study": s, "status": "missing"})
            continue
        x, y, zeros = [], [], 0
        with open(path, newline="") as fh:
            for r in csv.DictReader(fh):
                try:
                    area, sp = float(r["area"]), float(r["species"])
                except (KeyError, ValueError):
                    continue
                if area > 0 and sp > 0:
                    x.append(math.log(area))
                    y.append(math.log(sp))
                elif area > 0 and sp == 0:
                    zeros += 1
        n_zero += zeros
        if len(x) < MIN_ISLANDS or len(set(x)) < 3:
            rows.append({"study": s, "status": "too_few_islands", "n": len(x), "zeros": zeros})
            continue
        res = analyse(x, y)
        if res is None:
            rows.append({"study": s, "status": "singular", "n": len(x), "zeros": zeros})
            continue
        res.update({"study": s, "status": "used", "zeros": zeros})
        rows.append(res)
    used = [r for r in rows if r["status"] == "used"]
    m = len(used)
    dep = sum(1 for r in used if r["departs"])
    frac = dep / m if m else None
    if m < MIN_DATASETS:
        verdict = "NOT_ESTIMABLE"
    elif frac >= CONTRA_FRAC:
        verdict = "CONTRADICTED"
    elif frac <= SUPPORT_FRAC:
        verdict = "SUPPORTED"
    else:
        verdict = "NOT_SUPPORTED"
    os.makedirs(os.path.join(root, "results"), exist_ok=True)
    out = {"verdict": verdict, "premise": "E-PowerLawSAR", "datasets_used": m,
           "datasets_departing": dep, "fraction_departing": None if frac is None else round(frac, 4),
           "curved": sum(1 for r in used if r["curved"]),
           "z_outside_0_1": sum(1 for r in used if r["z_outside_0_1"]),
           "islands_with_zero_species_excluded": n_zero,
           "rule": {"min_islands": MIN_ISLANDS, "min_datasets": MIN_DATASETS,
                    "delta_aicc": DELTA_AICC, "contradicted_if_fraction_at_least": CONTRA_FRAC,
                    "supported_if_fraction_at_most": SUPPORT_FRAC}}
    with open(os.path.join(root, "results", "verdict.json"), "w") as fh:
        json.dump(out, fh, indent=2, sort_keys=True)
    keys = ["study", "status", "n", "zeros", "z", "z_lo", "z_hi", "aicc_power",
            "aicc_quadratic", "aicc_breakpoint", "curved", "z_outside_0_1", "departs"]
    with open(os.path.join(root, "results", "per_dataset.csv"), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(keys)
        for r in rows:
            w.writerow([round(r[k], 6) if isinstance(r.get(k), float) else r.get(k, "") for k in keys])
    print(json.dumps(out, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
