#!/usr/bin/env python3
import argparse
import csv
import pathlib

THEMES = [
    ("A.5", 37, "Organizational"),
    ("A.6", 8, "People"),
    ("A.7", 14, "Physical"),
    ("A.8", 34, "Technological"),
]

SECTOR_DRIVERS = {
    "sacco": "SASRA;KDPA",
    "fintech": "CBK;PCI-DSS;KDPA",
    "bank": "CBK;NPS-Act;KDPA",
    "fmcg": "KDPA;TISAX",
    "telecom": "CA-Kenya;KICA;KDPA",
}

OVERRIDES = {
    "A.5.1": ("Policies for information security", "Yes", "Implemented", "", "Board-approved ISMS policy published"),
    "A.5.9": ("Inventory of information and other associated assets", "Yes", "Implemented", "", "Maintained in assets.csv"),
    "A.5.15": ("Access control", "Yes", "Implemented", "RSK-01", "RBAC enforced on core production systems"),
    "A.5.18": ("Access rights", "Yes", "Implemented", "RSK-01", "Quarterly user access reviews enforced"),
    "A.5.24": ("Information security incident management planning", "Yes", "Implemented", "", "72-hour ODPC and regulator breach workflow"),
    "A.5.34": ("Privacy and protection of PII", "Yes", "Implemented", "RSK-02", "Aligned with Kenya Data Protection Act 2019"),
    "A.6.3": ("Information security awareness, education and training", "Yes", "Implemented", "", "Mandatory onboarding and annual security training"),
    "A.7.1": ("Physical security perimeters", "Yes", "Implemented", "", "Biometric and mantrap controls at server rooms"),
    "A.8.2": ("Privileged access rights", "Yes", "Partially Implemented", "RSK-01", "PAM enforced; quarterly DBA review overdue"),
    "A.8.13": ("Information backup", "Yes", "Implemented", "RSK-03", "Immutable off-site backups tested monthly"),
    "A.8.15": ("Logging", "Yes", "Implemented", "RSK-01", "Centralized SIEM log ingestion active"),
    "A.8.24": ("Use of cryptography", "Yes", "Partially Implemented", "RSK-02", "TLS 1.3 active; field-level PII encryption pending"),
}

def main():
    ap = argparse.ArgumentParser(description="Build 93-control ISO/IEC 27001:2022 SoA CSV")
    ap.add_argument("--sector", choices=SECTOR_DRIVERS.keys(), default="sacco")
    ap.add_argument("--out", default="data/soa.csv")
    args = ap.parse_args()

    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    default_driver = SECTOR_DRIVERS[args.sector]

    rows = []
    for prefix, count, theme in THEMES:
        for i in range(1, count + 1):
            cid = f"{prefix}.{i}"
            if cid in OVERRIDES:
                title, app, status, risks, just = OVERRIDES[cid]
            else:
                title = f"{theme} Control {cid}"
                app = "Yes"
                status = "Planned"
                risks = ""
                just = f"Required under {default_driver} baseline and ISMS risk treatment plan"
            rows.append([cid, theme, title, app, status, risks, default_driver, just])

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["control_id", "theme", "title", "applicable", "status", "risk_ids", "legal_driver", "justification"])
        w.writerows(rows)

    print(f"Generated {len(rows)} Annex A controls for sector '{args.sector}' -> {out_path}")

if __name__ == "__main__":
    main()
