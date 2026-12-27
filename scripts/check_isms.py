#!/usr/bin/env python3
import argparse
import csv
import pathlib
import re
import sys

VALID_TREATMENTS = {"Mitigate", "Accept", "Transfer", "Avoid"}


def rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def ids(val):
    return [x.strip() for x in val.split(";") if x.strip()]


def expected_rating(score):
    if score >= 15:
        return "Critical"
    if score >= 10:
        return "High"
    if score >= 5:
        return "Medium"
    return "Low"


def main():
    ap = argparse.ArgumentParser(description="Validate ISO/IEC 27001:2022 ISMS relational integrity")
    ap.add_argument("--dir", default="data", help="Directory containing ISMS CSV datasets")
    d = pathlib.Path(ap.parse_args().dir)

    assets = {r["asset_id"] for r in rows(d / "assets.csv")}
    risks = {r["risk_id"]: r for r in rows(d / "risks.csv")}
    soa = {r["control_id"]: r for r in rows(d / "soa.csv")}
    ncs = rows(d / "nc_log.csv")
    rtp_path = d / "rtp.csv"
    rtps = rows(rtp_path) if rtp_path.exists() else []

    err = []

    # 1. Enforce full 93-control Annex A Statement of Applicability
    if len(soa) != 93:
        err.append(f"SoA: expected 93 Annex A controls, found {len(soa)}")

    for cid, c in soa.items():
        if not c.get("justification", "").strip():
            err.append(f"{cid}: missing justification in SoA")
        for rid in ids(c.get("risk_ids", "")):
            if rid not in risks:
                err.append(f"{cid}: unknown risk '{rid}' in SoA")

    # 2. Validate Risks & Bidirectional SoA Links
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

        for a in ids(r.get("asset_ids", "")):
            if a not in assets:
                err.append(f"{rid}: missing asset '{a}'")

        for c in ids(r.get("control_ids", "")):
            if c not in soa or soa[c]["applicable"] != "Yes":
                err.append(f"{rid}: invalid or excluded control '{c}'")
            elif rid not in ids(soa[c].get("risk_ids", "")):
                err.append(f"{rid}->{c}: missing reverse link in SoA")

    # 3. Validate Risk Treatment Plan (data/rtp.csv) if present
    covered_risks = set()
    for t in rtps:
        tid = t["rtp_id"]
        rid = t["risk_id"]
        opt = t.get("treatment_option", "").strip()

        if rid not in risks:
            err.append(f"{tid}: unknown risk '{rid}'")
            continue
        covered_risks.add(rid)

        if opt not in VALID_TREATMENTS:
            err.append(f"{tid}: invalid treatment_option '{opt}'")

        rl = int(t["residual_likelihood"])
        ri = int(t["residual_impact"])
        rscore = int(t["residual_score"])
        rrating = t.get("residual_rating", "").strip()
        init_score = int(risks[rid]["score"])

        if not (1 <= rl <= 5 and 1 <= ri <= 5):
            err.append(f"{tid}: residual likelihood/impact out of 1..5 range")
        if rl * ri != rscore:
            err.append(f"{tid}: bad residual_score {rscore} (expected {rl * ri})")
        if rrating != expected_rating(rscore):
            err.append(f"{tid}: bad residual_rating '{rrating}' (expected '{expected_rating(rscore)}')")
        if opt == "Mitigate" and rscore >= init_score:
            err.append(f"{tid}: Mitigate option must reduce residual_score ({rscore}) below initial score ({init_score})")

        for c in ids(t.get("control_ids", "")):
            if c not in soa or soa[c]["applicable"] != "Yes":
                err.append(f"{tid}: invalid or excluded control '{c}'")

    if rtps:
        for rid in risks:
            if rid not in covered_risks:
                err.append(f"{rid}: missing entry in rtp.csv")

    # 4. Validate Nonconformity & Audit Findings Log (nc_log.csv)
    for n in ncs:
        ref = n["clause_or_control"].strip()
        if not re.match(r"^([4-9]|10)(\.\d+)*$|^A\.[5-8]\.\d+$", ref):
            err.append(f"{n['nc_id']}: invalid ISO clause or Annex A ref '{ref}'")
        if n.get("risk_id") and n["risk_id"] not in risks:
            err.append(f"{n['nc_id']}: unknown risk '{n['risk_id']}'")

    if err:
        sys.exit("\n".join(err))

    print(
        f"PASS: {len(assets)} assets, {len(risks)} risks, {len(rtps)} RTP items, "
        f"{len(soa)} controls, {len(ncs)} findings verified."
    )


if __name__ == "__main__":
    main()
