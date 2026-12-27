#!/usr/bin/env python3
import argparse
import csv
import pathlib
import re
import sys

def rows(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def ids(v):
    return [x.strip() for x in v.split(";") if x.strip()]

def expected_rating(score):
    if score >= 15:
        return "Critical"
    if score >= 10:
        return "High"
    if score >= 5:
        return "Medium"
    return "Low"

def main():
    ap = argparse.ArgumentParser(description="Validate ISO/IEC 27001 ISMS relational integrity")
    ap.add_argument("--dir", default="data")
    d = pathlib.Path(ap.parse_args().dir)
    assets = {r["asset_id"] for r in rows(d / "assets.csv")}
    risks = {r["risk_id"]: r for r in rows(d / "risks.csv")}
    soa = {r["control_id"]: r for r in rows(d / "soa.csv")}
    ncs = rows(d / "nc_log.csv")
    err = []

    for rid, r in risks.items():
        l_val = int(r["likelihood"])
        i_val = int(r["impact"])
        score = int(r["score"])
        rating = r.get("rating", "").strip()

        if not (1 <= l_val <= 5 and 1 <= i_val <= 5):
            err.append(f"{rid}: likelihood/impact out of 1..5 range")
        if l_val * i_val != score:
            err.append(f"{rid}: bad score {score} (expected {l_val * i_val})")
        if rating != expected_rating(score):
            err.append(f"{rid}: bad rating '{rating}' for score {score} (expected '{expected_rating(score)}')")

        for a in ids(r["asset_ids"]):
            if a not in assets:
                err.append(f"{rid}: missing asset {a}")
        for c in ids(r["control_ids"]):
            if c not in soa or soa[c]["applicable"] != "Yes":
                err.append(f"{rid}: invalid control {c}")
            elif rid not in ids(soa[c]["risk_ids"]):
                err.append(f"{rid}->{c}: missing reverse link in SoA")

    for n in ncs:
        ref = n["clause_or_control"].strip()
        if not re.match(r"^([4-9]|10)(\.\d+)*$|^A\.[5-8]\.\d+$", ref):
            err.append(f"{n['nc_id']}: invalid ref {ref}")
        if n["risk_id"] and n["risk_id"] not in risks:
            err.append(f"{n['nc_id']}: unknown risk {n['risk_id']}")

    if err:
        sys.exit("\n".join(err))
    print(f"PASS: {len(assets)} assets, {len(risks)} risks, {len(soa)} controls, {len(ncs)} findings.")

if __name__ == "__main__":
    main()
