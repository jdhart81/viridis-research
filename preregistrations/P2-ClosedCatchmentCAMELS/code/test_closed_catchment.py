"""Preregistered test of premise M-ClosedCatchment on CAMELS long-term water balances.

Run from the plan root (the folder holding code/, data/, results/):
    python3 -I code/test_closed_catchment.py

Inputs (semicolon-separated, keyed by gauge_id):
    data/camels_clim.txt   columns used: gauge_id, p_mean, pet_mean   (mm/day)
    data/camels_hydro.txt  columns used: gauge_id, q_mean             (mm/day)

Over a long record the storage change is negligible, so a closed catchment has E = P - Q with
0 <= E <= PET (up to a tolerance). A catchment is a closure violation if
    Q > (1 + TOL) * P                  (more water leaves than falls: import), or
    P - Q > (1 + TOL) * PET            (more water vanishes than energy can evaporate: export/abstraction).
Verdict on the share f of violating catchments among valid ones (fixed in advance):
    n < N_MIN            -> NOT_ESTIMABLE
    f <= F_SUPPORT       -> SUPPORTED
    f >= F_CONTRADICT    -> CONTRADICTED
    otherwise            -> NOT_SUPPORTED
"""
import json
import math
import os
import sys

TOL = 0.10
N_MIN = 100
F_SUPPORT = 0.05
F_CONTRADICT = 0.15

CLIM = os.path.join("data", "camels_clim.txt")
HYDRO = os.path.join("data", "camels_hydro.txt")
OUT = os.path.join("results", "verdict.json")


def write(verdict, **kw):
    os.makedirs("results", exist_ok=True)
    rec = {"verdict": verdict, "tolerance": TOL, "n_min": N_MIN,
           "f_support": F_SUPPORT, "f_contradict": F_CONTRADICT}
    rec.update(kw)
    with open(OUT, "w") as f:
        json.dump(rec, f, indent=2, sort_keys=True)
        f.write("\n")
    print(rec["verdict"])


def read_table(path, cols):
    """Return {gauge_id: {col: float or None}} for the requested columns."""
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = [ln.rstrip("\r\n") for ln in f if ln.strip()]
    if not lines:
        raise ValueError("empty file " + path)
    header = [h.strip().strip('"').lower() for h in lines[0].split(";")]
    need = ["gauge_id"] + cols
    missing = [c for c in need if c not in header]
    if missing:
        raise ValueError("%s lacks columns %s" % (path, missing))
    idx = {c: header.index(c) for c in need}
    out = {}
    for ln in lines[1:]:
        parts = [p.strip().strip('"') for p in ln.split(";")]
        if len(parts) < len(header):
            continue
        gid = parts[idx["gauge_id"]].lstrip("0") or "0"
        row = {}
        for c in cols:
            try:
                v = float(parts[idx[c]])
                row[c] = v if math.isfinite(v) else None
            except ValueError:
                row[c] = None
        out[gid] = row
    return out


def main():
    try:
        clim = read_table(CLIM, ["p_mean", "pet_mean"])
        hydro = read_table(HYDRO, ["q_mean"])
    except (OSError, ValueError) as e:
        write("NOT_ESTIMABLE", note=str(e))
        return 0
    n = 0
    imports = []
    exports = []
    for gid in sorted(set(clim) & set(hydro)):
        p = clim[gid]["p_mean"]
        pet = clim[gid]["pet_mean"]
        q = hydro[gid]["q_mean"]
        if p is None or pet is None or q is None or p <= 0 or pet <= 0 or q < 0:
            continue
        n += 1
        if q > (1 + TOL) * p:
            imports.append(gid)
        elif p - q > (1 + TOL) * pet:
            exports.append(gid)
    if n < N_MIN:
        write("NOT_ESTIMABLE", n_valid=n, note="fewer than N_MIN valid catchments")
        return 0
    k = len(imports) + len(exports)
    f = k / n
    if f <= F_SUPPORT:
        v = "SUPPORTED"
    elif f >= F_CONTRADICT:
        v = "CONTRADICTED"
    else:
        v = "NOT_SUPPORTED"
    write(v, n_valid=n, n_violations=k, share_violations=round(f, 6),
          n_import=len(imports), n_export=len(exports),
          import_gauges=imports, export_gauges=exports)
    return 0


if __name__ == "__main__":
    sys.exit(main())
