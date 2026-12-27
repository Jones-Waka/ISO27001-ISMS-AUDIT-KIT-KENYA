#!/usr/bin/env python3
import argparse
import csv
import pathlib

SECTORS = {
    "sacco": (
        "SASRA Guidelines; KDPA 2019",
        [("AST-01", "Core SACCO DB", "ICT Lead"), ("AST-02", "Mobile USSD API", "Digital Lead")],
        [("RSK-01", "Unauthorized ledger access", "AST-01", 4, 5, "A.5.15;A.8.2")],
    ),
    "fintech": (
        "CBK NPS Act; PCI DSS; KDPA",
        [("AST-01", "Payments API", "CTO"), ("AST-02", "KYC Vault", "DPO")],
        [("RSK-01", "API token hijack", "AST-01", 4, 5, "A.8.24")],
    ),
    "bank": (
        "CBK Prudential; NPS Act; KDPA",
        [("AST-01", "Core Banking", "CISO"), ("AST-02", "SWIFT Gateway", "Ops Lead")],
        [("RSK-01", "Privileged abuse", "AST-01", 3, 5, "A.8.2")],
    ),
    "fmcg": (
        "KDPA 2019; TISAX; OSHA",
        [("AST-01", "ERP Cluster", "IT Mgr"), ("AST-02", "Biometric Gate", "HR Mgr")],
        [("RSK-01", "Ransomware on ERP", "AST-01", 4, 5, "A.8.13")],
    ),
    "telecom": (
        "CA Kenya Rules; KICA; KDPA",
        [("AST-01", "Billing Core", "NOC Lead"), ("AST-02", "Subscriber HLR", "DPO")],
        [("RSK-01", "Subscriber PII leak", "AST-02", 4, 5, "A.8.24")],
    ),
}

def calc_rating(score):
    if score >= 15:
        return "Critical"
    if score >= 10:
        return "High"
    if score >= 5:
        return "Medium"
    return "Low"

def main():
    ap = argparse.ArgumentParser(description="Initialize sector-tailored ISO/IEC 27001 engagement workspace")
    ap.add_argument("--client", required=True)
    ap.add_argument("--sector", choices=SECTORS.keys(), required=True)
    ap.add_argument("--dest", required=True)
    a = ap.parse_args()

    out = pathlib.Path(a.dest)
    out.mkdir(parents=True, exist_ok=True)
    laws, assets, risks = SECTORS[a.sector]

    (out / "scope.md").write_text(
        f"# {a.client} ISMS Scope\n- Sector: {a.sector.upper()}\n- Statutes: {laws}\n- Stage: First-Time Audit\n",
        encoding="utf-8",
    )

    with open(out / "assets.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(
            [["asset_id", "name", "owner", "classification"], *[[x[0], x[1], x[2], "Restricted"] for x in assets]]
        )

    with open(out / "risks.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["risk_id", "title", "asset_ids", "likelihood", "impact", "score", "rating", "control_ids"])
        for rid, title, aid, l_val, i_val, ctrls in risks:
            score = l_val * i_val
            w.writerow([rid, title, aid, l_val, i_val, score, calc_rating(score), ctrls])

    with open(out / "nc_log.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow(
            ["nc_id", "grade", "clause_or_control", "risk_id", "finding", "corrective_action", "due_date", "status"]
        )

    print(f"Initialized {a.sector} engagement for {a.client} in {out}")

if __name__ == "__main__":
    main()
