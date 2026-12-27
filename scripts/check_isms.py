#!/usr/bin/env python3
import argparse
import csv
import pathlib
import sys


def load_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def split_ids(val):
    return [x.strip() for x in val.split(";") if x.strip()]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--dir", default="data")
    base = pathlib.Path(p.parse_args().dir)
    assets = {r["asset_id"]: r for r in load_rows(base / "assets.csv")}
    risks = {r["risk_id"]: r for r in load_rows(base / "risks.csv")}
    soa = {r["control_id"]: r for r in load_rows(base / "soa.csv")}
    ncs = load_rows(base / "nc_log.csv")
    errors = []

    for rid, r in risks.items():
        if int(r["likelihood"]) * int(r["impact"]) != int(r["score"]):
            errors.append(f"{rid}: score mismatch")
        for aid in split_ids(r["asset_ids"]):
            if aid not in assets:
                errors.append(f"{rid}: unknown asset {aid}")
        for cid in split_ids(r["control_ids"]):
            if cid not in soa or soa[cid]["applicable"] != "Yes":
                errors.append(f"{rid}: invalid/excluded control {cid}")

    for cid, c in soa.items():
        if not c["justification"].strip():
            errors.append(f"{cid}: missing justification")
        for rid in split_ids(c["risk_ids"]):
            if rid not in risks:
                errors.append(f"{cid}: unknown risk {rid}")

    for n in ncs:
        if n["risk_id"] and n["risk_id"] not in risks:
            errors.append(f"{n['nc_id']}: unknown risk {n['risk_id']}")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit(1)
    print(f"OK: {len(assets)} assets, {len(risks)} risks, {len(soa)} controls, {len(ncs)} findings verified.")


if __name__ == "__main__":
    main()

