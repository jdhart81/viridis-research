"""Preregistered test of premise E-FuCurve on the CAMELS (US) catchment attributes.

Premise: a catchment's long-term mean evaporative fraction E/P equals
F(phi) = 1 + phi - (1 + phi**w)**(1/w) at its aridity index phi = E0/P, for a single
catchment-specific w >= 1 that stays constant over the record.

Two consequences are tested, with thresholds fixed in PLAN.md:
  A. Feasibility: with w >= 1, F lies strictly between 0 and min(1, phi), so the observed
     E/P = 1 - runoff_ratio must lie in [0, min(1, phi)] up to a tolerance.
  B. Constancy of w: if one w holds over the record while P varies from year to year and E0
     stays at its mean, the precipitation elasticity of streamflow must equal
     eps_fu = 1 + phi * F'(phi) / (1 - F(phi)) at the w fitted to the long-term means.
     It is compared with the observed nonparametric elasticity (CAMELS stream_elas).

Inputs (semicolon-separated text, header row, columns found by name):
  data/camels_clim.txt   gauge_id, p_mean, pet_mean
  data/camels_hydro.txt  gauge_id, runoff_ratio, stream_elas
Output: results/verdict.json
Standard library only.
"""

import json
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Thresholds fixed at registration (see PLAN.md).
MIN_CATCHMENTS = 100
TOL_LIMIT = 0.05          # tolerance on the Budyko limits for E/P
REL_TOL_ELAS = 0.5        # |eps_obs - eps_fu| <= REL_TOL_ELAS * eps_fu counts as agreement
W_MIN, W_MAX = 1.0, 200.0
SUP_MAX_VIOL, SUP_MIN_AGREE, SUP_MIN_RHO = 0.05, 0.60, 0.30
CON_MAX_VIOL, CON_MIN_AGREE, CON_MIN_RHO = 0.10, 0.40, 0.10


def read_table(path):
    with open(path, encoding="utf-8-sig") as f:
        lines = [ln.strip() for ln in f if ln.strip()]
    if not lines:
        return []
    sep = ";" if ";" in lines[0] else ("\t" if "\t" in lines[0] else ",")
    header = [h.strip().lower() for h in lines[0].split(sep)]
    rows = []
    for ln in lines[1:]:
        parts = [p.strip() for p in ln.split(sep)]
        if len(parts) != len(header):
            continue
        rows.append(dict(zip(header, parts)))
    return rows


def num(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def fu(phi, w):
    return 1.0 + phi - (1.0 + phi ** w) ** (1.0 / w)


def fu_prime(phi, w):
    return 1.0 - phi ** (w - 1.0) * (1.0 + phi ** w) ** (1.0 / w - 1.0)


def fit_w(phi, ef):
    """F is increasing in w; bisect on log w in [W_MIN, W_MAX]."""
    lo, hi = math.log(W_MIN), math.log(W_MAX)
    if ef >= fu(phi, W_MAX):
        return W_MAX
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if fu(phi, math.exp(mid)) < ef:
            lo = mid
        else:
            hi = mid
    return math.exp(0.5 * (lo + hi))


def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = 0.5 * (i + j) + 1.0
        i = j + 1
    return r


def spearman(xs, ys):
    rx, ry = ranks(xs), ranks(ys)
    n = len(xs)
    mx, my = sum(rx) / n, sum(ry) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    sxx = sum((a - mx) ** 2 for a in rx)
    syy = sum((b - my) ** 2 for b in ry)
    if sxx <= 0 or syy <= 0:
        return None
    return sxy / math.sqrt(sxx * syy)


def main():
    out_path = os.path.join(ROOT, "results", "verdict.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)

    clim = {r.get("gauge_id"): r for r in read_table(os.path.join(ROOT, "data", "camels_clim.txt"))}
    hydro = {r.get("gauge_id"): r for r in read_table(os.path.join(ROOT, "data", "camels_hydro.txt"))}

    records = []
    for gid in sorted(set(clim) & set(hydro)):
        if gid is None:
            continue
        p, pet = num(clim[gid].get("p_mean")), num(clim[gid].get("pet_mean"))
        rr, el = num(hydro[gid].get("runoff_ratio")), num(hydro[gid].get("stream_elas"))
        if p is None or pet is None or rr is None or el is None or p <= 0 or pet <= 0:
            continue
        records.append((gid, pet / p, 1.0 - rr, el))

    n = len(records)
    result = {"premise": "E-FuCurve", "n_catchments": n,
              "thresholds": {"min_catchments": MIN_CATCHMENTS, "tol_limit": TOL_LIMIT,
                             "rel_tol_elasticity": REL_TOL_ELAS,
                             "supported": {"max_violation": SUP_MAX_VIOL, "min_agreement": SUP_MIN_AGREE,
                                           "min_spearman": SUP_MIN_RHO},
                             "contradicted_if_any": {"violation_above": CON_MAX_VIOL,
                                                     "agreement_below": CON_MIN_AGREE,
                                                     "spearman_below": CON_MIN_RHO}}}

    if n < MIN_CATCHMENTS:
        result.update(verdict="NOT_ESTIMABLE", reason="fewer than %d usable catchments" % MIN_CATCHMENTS)
        write(out_path, result)
        return

    n_viol = 0
    obs, pred = [], []
    for gid, phi, ef, el in records:
        upper = min(1.0, phi)
        if ef < -TOL_LIMIT or ef > upper + TOL_LIMIT:
            n_viol += 1
            continue
        if not (0.0 < ef < upper):
            continue  # within tolerance of a limit: w is not identified
        w = fit_w(phi, ef)
        f = fu(phi, w)
        if 1.0 - f <= 0:
            continue
        obs.append(el)
        pred.append(1.0 + phi * fu_prime(phi, w) / (1.0 - f))

    frac_viol = n_viol / n
    m = len(obs)
    result.update(n_limit_violations=n_viol, frac_limit_violations=round(frac_viol, 6),
                  n_fitted=m)
    if m < MIN_CATCHMENTS:
        if frac_viol > CON_MAX_VIOL:
            result.update(verdict="CONTRADICTED", reason="limit violations above threshold")
        else:
            result.update(verdict="NOT_ESTIMABLE", reason="fewer than %d catchments with a fitted w" % MIN_CATCHMENTS)
        write(out_path, result)
        return

    agree = sum(1 for o, q in zip(obs, pred) if abs(o - q) <= REL_TOL_ELAS * abs(q))
    frac_agree = agree / m
    rho = spearman(obs, pred)
    med_obs = sorted(obs)[m // 2]
    med_pred = sorted(pred)[m // 2]
    result.update(frac_elasticity_agreement=round(frac_agree, 6),
                  spearman_obs_vs_fu=None if rho is None else round(rho, 6),
                  median_elasticity_observed=round(med_obs, 6),
                  median_elasticity_fu=round(med_pred, 6))

    rho_v = -1.0 if rho is None else rho
    if frac_viol > CON_MAX_VIOL or frac_agree < CON_MIN_AGREE or rho_v < CON_MIN_RHO:
        verdict = "CONTRADICTED"
    elif frac_viol <= SUP_MAX_VIOL and frac_agree >= SUP_MIN_AGREE and rho_v >= SUP_MIN_RHO:
        verdict = "SUPPORTED"
    else:
        verdict = "NOT_SUPPORTED"
    result["verdict"] = verdict
    write(out_path, result)


def write(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, sort_keys=True)
        f.write("\n")
    print(obj.get("verdict"))


if __name__ == "__main__":
    sys.exit(main())
