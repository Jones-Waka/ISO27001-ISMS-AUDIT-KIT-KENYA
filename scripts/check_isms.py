#!/usr/bin/env python3
import argparse
import csv
import pathlib
import re
import sys

VALID_TREATMENTS = {"Mitigate", "Accept", "Transfer", "Avoid"}
EXEC_APPROVERS = ("CEO", "BOARD", "MANAGING DIRECTOR", "CISO")

def rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def ids(val):
    return [x.strip() for x in (val or "").split(";") if x.strip()]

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
    obj_path = d / "objectives.csv"
    objs = rows(obj_path) if obj_path.exists() else []

    err = []

    # 1. Enforce full 93-control Annex A Statement of Applicability & 2-sentence rationale
    if len(soa) != 93:
        err.append(f"SoA: expected 93 Annex A controls, found {len(soa)}")

    for cid, c in soa.items():
        just = (c.get("justification") or "").strip()
        sentences = [s.strip() for s in just.split(".") if s.strip()]
        if len(sentences) < 2:
            err.append(f"{cid}: SoA justification must contain at least 2 complete sentences (found {len(sentences)})")
        for rid in ids(c.get("risk_ids")):
            if rid not in risks:
                err.append(f"{cid}: unknown risk '{rid}' in SoA")

    # 2. Validate Risks & Bidirectional SoA Links
    for rid, r in risks.items():
        l_val = int(r["likelihood"])
        i_val = int(r["impact"])
        score = int(r["score"])
        rating = (r.get("rating") or "").strip()

        if not (1 <= l_val <= 5 and 1 <= i_val <= 5):
            err.append(f"{rid}: likelihood/impact out of 1..5 range")
        if l_val * i_val != score:
            err.append(f"{rid}: bad score {score} (expected {l_val * i_val})")
        if rating != expected_rating(score):
            err.append(f"{rid}: bad rating '{rating}' for score {score} (expected '{expected_rating(score)}')")

        for a in ids(r.get("asset_ids")):
            if a not in assets:
                err.append(f"{rid}: missing asset '{a}'")

        for c in ids(r.get("control_ids")):
            if c not in soa or soa[c]["applicable"] != "Yes":
                err.append(f"{rid}: invalid or excluded control '{c}'")
            elif rid not in ids(soa[c].get("risk_ids")):
                err.append(f"{rid}->{c}: missing reverse link in SoA")

    # 3. Validate Risk Treatment Plan & Clause 6.1.3(f) Residual Risk Sign-Off & Conditions
    covered_risks = set()
    for t in rtps:
        tid = t["rtp_id"]
        rid = t["risk_id"]
        opt = (t.get("treatment_option") or "").strip()

        if rid not in risks:
            err.append(f"{tid}: unknown risk '{rid}'")
            continue
        covered_risks.add(rid)

        if opt not in VALID_TREATMENTS:
            err.append(f"{tid}: invalid treatment_option '{opt}'")

        rl = int(t["residual_likelihood"])
        ri = int(t["residual_impact"])
        rscore = int(t["residual_score"])
        rrating = (t.get("residual_rating") or "").strip()
        init_score = int(risks[rid]["score"])

        if not (1 <= rl <= 5 and 1 <= ri <= 5):
            err.append(f"{tid}: residual likelihood/impact out of 1..5 range")
        if rl * ri != rscore:
            err.append(f"{tid}: bad residual_score {rscore} (expected {rl * ri})")
        if rrating != expected_rating(rscore):
            err.append(f"{tid}: bad residual_rating '{rrating}' (expected '{expected_rating(rscore)}')")
        if opt == "Mitigate" and rscore >= init_score:
            err.append(f"{tid}: Mitigate option must reduce residual_score ({rscore}) below initial score ({init_score})")

        approver = (t.get("approved_by") or "").strip()
        app_date = (t.get("approval_date") or "").strip()
        conditions = (t.get("acceptance_conditions") or "").strip()
        rev_date = (t.get("review_by_date") or "").strip()

        if not approver:
            err.append(f"{tid}: missing Clause 6.1.3(f) approved_by sign-off")
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", app_date):
            err.append(f"{tid}: invalid or missing approval_date '{app_date}' (expected YYYY-MM-DD)")
        if not conditions:
            err.append(f"{tid}: missing Clause 6.1.3(f) acceptance_conditions")
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", rev_date):
            err.append(f"{tid}: invalid or missing review_by_date '{rev_date}' (expected YYYY-MM-DD)")
        if rscore >= 10 and not any(k in approver.upper() for k in EXEC_APPROVERS):
            err.append(f"{tid}: High/Critical residual risk ({rscore}) requires CEO, Board, Managing Director, or CISO sign-off")

        for c in ids(t.get("control_ids")):
            if c not in soa or soa[c]["applicable"] != "Yes":
                err.append(f"{tid}: invalid or excluded control '{c}'")

    if rtps:
        for rid in risks:
            if rid not in covered_risks:
                err.append(f"{rid}: missing entry in rtp.csv")

    # 4. Validate Nonconformity & Audit Findings Log (nc_log.csv)
    for n in ncs:
        ref = (n.get("clause_or_control") or "").strip()
        if not re.match(r"^([4-9]|10)(\.\d+)*$|^A\.[5-8]\.\d+$", ref):
            err.append(f"{n['nc_id']}: invalid ISO clause or Annex A ref '{ref}'")
        if n.get("risk_id") and n["risk_id"] not in risks:
            err.append(f"{n['nc_id']}: unknown risk '{n['risk_id']}'")

    # 5. Validate Clause 6.2 Information Security Objectives (objectives.csv)
    for o in objs:
        oid = o["objective_id"]
        linked_risks = ids(o.get("risk_ids"))
        if not linked_risks:
            err.append(f"{oid}: Clause 6.2 objective must link to at least one risk_id")
        for rid in linked_risks:
            if rid not in risks:
                err.append(f"{oid}: unknown risk '{rid}' in objectives.csv")
        src = (o.get("data_source") or "").strip().lower()
        if not src or src in {"tbd", "to be determined", "n/a"}:
            err.append(f"{oid}: missing or TBD data_source")

    # 6. Validate Clause 7.5 Document Control & Clause 4.2 Interested Parties
    doc_path = d / "document_control.csv"
    doc_count = 0
    if doc_path.exists():
        docs = rows(doc_path)
        doc_count = len(docs)
        for doc in docs:
            did = doc["doc_id"]
            if not (doc.get("approved_by") or "").strip():
                err.append(f"{did}: missing Clause 7.5 approved_by")
            if not re.match(r"^\d{4}-\d{2}-\d{2}$", (doc.get("next_review_date") or "").strip()):
                err.append(f"{did}: invalid next_review_date")

    ip_path = d / "interested_parties.csv"
    ip_count = 0
    if ip_path.exists():
        ips = rows(ip_path)
        ip_count = len(ips)
        for ip in ips:
            for rid in ids(ip.get("linked_risk_ids")):
                if rid not in risks:
                    err.append(f"{ip['party_id']}: unknown linked risk '{rid}'")

    # 7. Validate Clause 9.2 Recurring Audit Schedule (Independence & 3-Cycle Rotation)
    sched_path = d.parent / "05-internal-audit" / "audit_schedule.csv"
    sched_count = 0
    if sched_path.exists():
        sched_rows = rows(sched_path)
        sched_count = len(sched_rows)
        domain_history = {}
        for row in sorted(sched_rows, key=lambda x: x["scheduled_window"]):
            aid = row["audit_id"]
            auditor = (row.get("lead_auditor") or "").strip()
            auditee = (row.get("auditee_owner") or "").strip()
            domain = (row.get("scope_domain") or "").strip()
            if auditor and auditor == auditee:
                err.append(f"{aid}: ISO 19011 independence violation (lead_auditor == auditee_owner)")
            hist = domain_history.setdefault(domain, [])
            hist.append(auditor)
            if len(hist) >= 3 and len(set(hist[-3:])) == 1:
                err.append(f"{aid}: auditor rotation violation — '{auditor}' assigned to '{domain}' 3 consecutive cycles")

    if err:
        sys.exit("\n".join(err))

    print(
        f"PASS: {len(assets)} assets, {len(risks)} risks, {len(rtps)} RTP items (Clause 6.1.3f signed off), "
        f"{len(objs)} objectives, {doc_count} controlled docs, {ip_count} interested parties, "
        f"{sched_count} scheduled audits, {len(soa)} controls, {len(ncs)} findings verified."
    )

if __name__ == "__main__":
    main()
