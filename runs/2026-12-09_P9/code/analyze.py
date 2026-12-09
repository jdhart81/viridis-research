"""Test of premise M-LevinsMeanField on Hydrilla rock-pool occupancy surveys.

Mean-field (global dispersal, identical patches) implies that, within one survey round, the
probability that an empty pool is occupied at its next survey does not depend on how far the
pool is from the nearest occupied pool.  We fit a logistic model of colonisation with one
fixed effect per origin round (Year, Month) and slope beta on x = log10(1 + distance in m) and
apply the decision rule in PLAN.md.  Standard library only.  Run from the plan root.
"""
import csv
import json
import math
import os

DATA = os.path.join("data", "All_Data.csv")
OUT = os.path.join("results", "verdict.json")

ALPHA = 0.01                 # LRT significance level
OR_LO, OR_HI = 2.0 / 3.0, 1.5  # equivalence bounds on the odds ratio per tenfold distance
MIN_EVENTS = 30
MIN_AT_RISK = 200


def num(v):
    if v is None:
        return None
    v = v.strip()
    if v == "" or v.upper() in ("NA", "NAN", "NULL", "."):
        return None
    try:
        return float(v)
    except ValueError:
        return None


def date_key(row):
    y, d = num(row.get("Year")), num(row.get("Day"))
    if y is not None and d is not None:
        return (y, d)
    parts = (row.get("Date_Collected") or "").strip().split("/")
    if len(parts) == 3:
        m, dd, yy = (num(p) for p in parts)
        if None not in (m, dd, yy):
            if yy < 100:
                yy += 2000
            return (yy, m * 31 + dd)
    return None


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    rows = [{k.strip(): v for k, v in r.items() if k is not None} for r in rows]
    by_pool = {}
    for r in rows:
        pid = (r.get("Pool_ID") or "").strip()
        occ = num(r.get("Hydrilla"))
        key = date_key(r)
        if pid == "" or occ not in (0.0, 1.0) or key is None:
            continue
        month = num(r.get("Month"))
        rnd = (key[0], month if month is not None else key[1])
        by_pool.setdefault(pid, []).append((key, rnd, int(occ), num(r.get("Dist_hyd_m"))))
    return by_pool


def transitions(by_pool):
    """Colonisation trials: (round, x, outcome) for consecutive surveys starting empty."""
    out = []
    for surveys in by_pool.values():
        surveys.sort(key=lambda s: s[0])
        for a, b in zip(surveys, surveys[1:]):
            if a[0] == b[0] or a[2] != 0 or a[3] is None or a[3] < 0:
                continue
            out.append((a[1], math.log10(1.0 + a[3]), b[2]))
    return out


def solve(A, b):
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        if abs(M[p][c]) < 1e-12:
            raise ArithmeticError("singular")
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                if f:
                    for k in range(c, n + 1):
                        M[r][k] -= f * M[c][k]
    return [M[i][n] / M[i][i] for i in range(n)]


def loglik(theta, data, K, with_slope):
    ll = 0.0
    for g, x, y in data:
        eta = theta[g] + (theta[K] * x if with_slope else 0.0)
        ll += y * eta - (math.log1p(math.exp(eta)) if eta < 30 else eta)
    return ll


def fit(data, K, with_slope, iters=100):
    P = K + 1 if with_slope else K
    theta = [0.0] * (K + 1)
    ll = loglik(theta, data, K, with_slope)
    for _ in range(iters):
        grad = [0.0] * P
        H = [[0.0] * P for _ in range(P)]
        for g, x, y in data:
            eta = theta[g] + (theta[K] * x if with_slope else 0.0)
            mu = 1.0 / (1.0 + math.exp(-eta))
            w = mu * (1.0 - mu)
            idx = [(g, 1.0)] + ([(K, x)] if with_slope else [])
            for i, vi in idx:
                grad[i] += (y - mu) * vi
                for j, vj in idx:
                    H[i][j] += w * vi * vj
        step = solve(H, grad)
        t = 1.0
        while True:
            new = theta[:]
            for i in range(P):
                new[i] += t * step[i]
            nll = loglik(new, data, K, with_slope)
            if nll >= ll - 1e-10 or t < 1e-6:
                break
            t /= 2.0
        theta, done = new, abs(nll - ll) < 1e-9
        ll = nll
        if done:
            cov = None
            if with_slope:
                cov = solve(H, [0.0] * K + [1.0])[K]
            return theta, ll, cov
    raise ArithmeticError("no convergence")


def main():
    os.makedirs("results", exist_ok=True)
    res = {"premise": "M-LevinsMeanField", "data": DATA}
    trials = transitions(load(DATA))
    # Rounds where every trial has the same outcome carry no information on beta.
    tally = {}
    for g, _, y in trials:
        tally.setdefault(g, [0, 0])[y] += 1
    keep = sorted(g for g, (n0, n1) in tally.items() if n0 > 0 and n1 > 0)
    gid = {g: i for i, g in enumerate(keep)}
    data = [(gid[g], x, y) for g, x, y in trials if g in gid]
    K = len(keep)
    events = sum(y for _, _, y in data)
    res.update({"trials_total": len(trials), "trials_informative": len(data),
                "colonisations": events, "rounds": K})
    verdict = None
    if len(data) < MIN_AT_RISK or events < MIN_EVENTS or K == 0:
        verdict, res["reason"] = "NOT_ESTIMABLE", "too few informative colonisation trials"
    else:
        try:
            _, ll0, _ = fit(data, K, False)
            th1, ll1, var = fit(data, K, True)
        except ArithmeticError as exc:
            verdict, res["reason"] = "NOT_ESTIMABLE", "fit failed: %s" % exc
    if verdict is None:
        beta = th1[K]
        se = math.sqrt(var) if var and var > 0 else float("inf")
        lr = max(0.0, 2.0 * (ll1 - ll0))
        p = math.erfc(math.sqrt(lr / 2.0))
        lo, hi = beta - 1.959964 * se, beta + 1.959964 * se
        or10 = math.exp(beta)
        res.update({"beta_log10_distance": beta, "se": se, "ci95": [lo, hi],
                    "odds_ratio_per_tenfold_distance": or10, "lrt_stat": lr, "lrt_p": p})
        if p < ALPHA and (or10 < OR_LO or or10 > OR_HI):
            verdict = "CONTRADICTED"
        elif math.log(OR_LO) < lo and hi < math.log(OR_HI):
            verdict = "SUPPORTED"
        else:
            verdict = "NOT_SUPPORTED"
    res["verdict"] = verdict
    with open(OUT, "w") as fh:
        json.dump(res, fh, indent=2, sort_keys=True)
    print(verdict)


if __name__ == "__main__":
    main()
