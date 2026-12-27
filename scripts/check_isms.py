#!/usr/bin/env python3
import argparse, csv, pathlib, re, sys

def rows(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def ids(v):
    return [x.strip() for x in v.split(";") if x.strip()]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default="data")
    d = pathlib.Path(ap.parse_args().dir)
    assets = {r["asset_id"] for r in rows(d / "assets.csv")}
    risks = {r["risk_id"]: r for r in rows(d / "risks.csv")}
    soa = {r["control_id"]: r for r in rows(d / "soa.csv")}
    ncs = rows(d / "nc_log.csv")
    err = []

    for rid, r in risks.items():
        if int(r["likelihood"]) * int(r["impact"]) != int(r["score"]):
            err.append(f"{rid}: bad score")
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
