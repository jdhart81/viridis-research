"""Pre-registered test of premise M-LinearEmissionFactor on EPA CAMPD daily unit data.

For every fossil generating unit in the input file, fit log(CO2 mass) = a + b * log(gross load)
over its operating days. The premise (emissions = amount * factor, factor independent of the
amount) implies b = 1. Decision rule (fixed in PLAN.md):
  eligible unit: >= 60 days with gross load > 0 and CO2 > 0, no positive steam load,
                 P90/P10 ratio of daily gross load >= 1.5
  fewer than 10 eligible units                                   -> NOT_ESTIMABLE
  |median b - 1| <= 0.05 and share(|b - 1| <= 0.10) >= 2/3        -> SUPPORTED
  |median b - 1| >  0.10 or  share(|b - 1| <= 0.10) <  1/3        -> CONTRADICTED
  otherwise                                                       -> NOT_SUPPORTED
Standard library only. Run from the plan folder: python3 code/test_linear_factor.py
"""
import csv
import json
import math
import os
import statistics

INPUT = os.path.join("data", "emissions-daily-2020-in.csv")
OUT = os.path.join("results", "verdict.json")

MIN_DAYS = 60
MIN_SPREAD = 1.5
MIN_UNITS = 10
TOL_MEDIAN_SUPPORT = 0.05
TOL_UNIT = 0.10
TOL_MEDIAN_CONTRA = 0.10
SHARE_SUPPORT = 2.0 / 3.0
SHARE_CONTRA = 1.0 / 3.0


def norm(s):
    return "".join(ch for ch in s.lower() if ch.isalnum())


def find_col(header, *keys):
    for i, h in enumerate(header):
        n = norm(h)
        if all(k in n for k in keys):
            return i
    return None


def num(s):
    s = (s or "").strip()
    if s == "":
        return None
    try:
        return float(s)
    except ValueError:
        return None


def quantile(xs, q):
    xs = sorted(xs)
    pos = q * (len(xs) - 1)
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    return xs[lo] + (xs[hi] - xs[lo]) * (pos - lo)


def slope(xs, ys):
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return sxy / sxx if sxx > 0 else None


def write(result):
    os.makedirs("results", exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(result, f, indent=2, sort_keys=True)
    print(json.dumps({k: result[k] for k in ("verdict", "n_eligible_units")}))


def main():
    result = {"premise": "M-LinearEmissionFactor", "input": INPUT, "verdict": "NOT_ESTIMABLE",
              "n_eligible_units": 0}
    if not os.path.exists(INPUT):
        result["reason"] = "input file missing"
        return write(result)
    with open(INPUT, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        header = next(reader, [])
        c_fac = find_col(header, "facility", "id")
        c_unit = find_col(header, "unit", "id")
        c_load = find_col(header, "gross", "load")
        c_co2 = find_col(header, "co2", "mass")
        c_steam = find_col(header, "steam", "load")
        if None in (c_fac, c_unit, c_load, c_co2):
            result["reason"] = "required columns not found"
            result["header"] = header
            return write(result)
        units = {}
        steam_units = set()
        n_rows = 0
        for row in reader:
            n_rows += 1
            if len(row) <= max(c_fac, c_unit, c_load, c_co2):
                continue
            key = (row[c_fac].strip(), row[c_unit].strip())
            if c_steam is not None and c_steam < len(row):
                st = num(row[c_steam])
                if st is not None and st > 0:
                    steam_units.add(key)
            load = num(row[c_load])
            co2 = num(row[c_co2])
            if load is None or co2 is None or load <= 0 or co2 <= 0:
                continue
            units.setdefault(key, []).append((load, co2))
    per_unit = []
    for key in sorted(units):
        obs = units[key]
        if key in steam_units or len(obs) < MIN_DAYS:
            continue
        loads = [o[0] for o in obs]
        p10, p90 = quantile(loads, 0.10), quantile(loads, 0.90)
        if p10 <= 0 or p90 / p10 < MIN_SPREAD:
            continue
        b = slope([math.log(o[0]) for o in obs], [math.log(o[1]) for o in obs])
        if b is None:
            continue
        per_unit.append({"facility_id": key[0], "unit_id": key[1], "n_days": len(obs),
                         "p90_p10_load_ratio": round(p90 / p10, 4), "elasticity": round(b, 6)})
    result["n_rows"] = n_rows
    result["n_units_with_data"] = len(units)
    result["n_eligible_units"] = len(per_unit)
    result["units"] = per_unit
    if len(per_unit) < MIN_UNITS:
        result["reason"] = "fewer than %d eligible units" % MIN_UNITS
        return write(result)
    bs = [u["elasticity"] for u in per_unit]
    med = statistics.median(bs)
    share = sum(1 for b in bs if abs(b - 1) <= TOL_UNIT) / len(bs)
    result["median_elasticity"] = round(med, 6)
    result["share_within_tolerance"] = round(share, 6)
    result["elasticity_p25"] = round(quantile(bs, 0.25), 6)
    result["elasticity_p75"] = round(quantile(bs, 0.75), 6)
    if abs(med - 1) <= TOL_MEDIAN_SUPPORT and share >= SHARE_SUPPORT:
        result["verdict"] = "SUPPORTED"
    elif abs(med - 1) > TOL_MEDIAN_CONTRA or share < SHARE_CONTRA:
        result["verdict"] = "CONTRADICTED"
    else:
        result["verdict"] = "NOT_SUPPORTED"
    return write(result)


if __name__ == "__main__":
    main()
