#!/usr/bin/env python3
import argparse
import collections
import csv
import pathlib


def load_csv(path):
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    ap = argparse.ArgumentParser(description="Generate ISO/IEC 27001 Stage 1 Readiness & KPI Scorecard")
    ap.add_argument("--dir", default="data", help="Directory containing ISMS CSV datasets")
    ap.add_argument("--out", help="Optional Markdown output path (e.g., 05-internal-audit/stage1-scorecard.md)")
    args = ap.parse_args()

    d = pathlib.Path(args.dir)
    assets = load_csv(d / "assets.csv")
    risks = load_csv(d / "risks.csv")
    rtps = load_csv(d / "rtp.csv")
    soa = load_csv(d / "soa.csv")
    ncs = load_csv(d / "nc_log.csv")
    objectives = load_csv(d / "objectives.csv")

    # 1. Annex A Implementation Breakdown
    applicable = [c for c in soa if (c.get("applicable") or "").strip() == "Yes"]
    status_counts = collections.Counter((c.get("status") or "Planned").strip() for c in applicable)
    impl = status_counts.get("Implemented", 0)
    part = status_counts.get("Partially Implemented", 0)
    plan = status_counts.get("Planned", 0)
    total_app = len(applicable) or 1
    readiness_pct = round(((impl + 0.5 * part) / total_app) * 100, 1)

    # 2. Risk & Residual Risk Distribution
    init_ratings = collections.Counter((r.get("rating") or "Unrated").strip() for r in risks)
    res_ratings = collections.Counter((t.get("residual_rating") or "Unrated").strip() for t in rtps)
    signed_off = sum(1 for t in rtps if (t.get("approved_by") or "").strip())

    # 3. Internal Audit Nonconformities
    open_ncs = [n for n in ncs if (n.get("status") or "").strip().lower() != "closed"]
    open_major = sum(1 for n in open_ncs if (n.get("grade") or "").strip() == "Major")
    open_minor = sum(1 for n in open_ncs if (n.get("grade") or "").strip() == "Minor")
    open_ofi = sum(1 for n in open_ncs if (n.get("grade") or "").strip() == "OFI")

    # 4. Clause 6.2 Information Security Objectives
    obj_counts = collections.Counter((o.get("status") or "Planned").strip() for o in objectives)
    obj_on_track = obj_counts.get("On Track", 0)
    obj_in_progress = obj_counts.get("In Progress", 0)
    obj_at_risk = obj_counts.get("At Risk", 0)

    # 5. Stage 1 Certification Gate Decision
    if open_major > 0:
        gate = "HOLD — Close open Major Nonconformity(s) before Stage 1 external audit"
    elif open_minor > 0 or signed_off < len(rtps) or obj_at_risk > 0:
        gate = "CONDITIONAL — Remediate open Minor NC(s), At-Risk KPIs, & verify Clause 6.1.3(f) sign-offs"
    else:
        gate = "READY — Cleared for Stage 1 Certification Body Submission"

    report = "\n".join([
        "# ISO/IEC 27001:2022 Stage 1 Readiness & KPI Scorecard",
        "",
        f"**Stage 1 Gate Verdict:** `{gate}`",
        "",
        "## 1. Annex A Control Readiness (93 Controls)",
        f"- **Applicable Controls:** {len(applicable)} / {len(soa)}",
        f"- **Implemented:** {impl} | **Partially Implemented:** {part} | **Planned:** {plan}",
        f"- **Weighted Control Readiness Score:** **{readiness_pct}%**",
        "",
        "## 2. Risk Posture & Clause 6.1.3(f) Governance",
        f"- **Scoped Assets:** {len(assets)} | **Identified Risks:** {len(risks)}",
        f"- **Initial Risk Profile:** Critical: {init_ratings['Critical']}, High: {init_ratings['High']}, Medium: {init_ratings['Medium']}, Low: {init_ratings['Low']}",
        f"- **Residual Risk Profile:** Critical: {res_ratings['Critical']}, High: {res_ratings['High']}, Medium: {res_ratings['Medium']}, Low: {res_ratings['Low']}",
        f"- **Clause 6.1.3(f) Residual Risk Sign-Offs:** {signed_off} / {len(rtps)} approved",
        "",
        "## 3. Internal Audit Findings (`nc_log.csv`)",
        f"- **Open Major NCs:** {open_major} (Certification Blocker)",
        f"- **Open Minor NCs:** {open_minor}",
        f"- **Open OFIs:** {open_ofi}",
        "",
        f"## 4. Clause 6.2 Information Security Objectives ({len(objectives)} Tracked)",
        f"- **On Track:** {obj_on_track} | **In Progress:** {obj_in_progress} | **At Risk:** {obj_at_risk}",
    ])

    print(report)
    if args.out:
        out_path = pathlib.Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(report + "\n", encoding="utf-8")
        print(f"\nSaved scorecard -> {out_path}")


if __name__ == "__main__":
    main()
