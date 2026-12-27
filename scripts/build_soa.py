#!/usr/bin/env python3
import argparse
import csv
import pathlib

SECTOR_DRIVERS = {
    "sacco": "SASRA;KDPA",
    "fintech": "CBK;PCI-DSS;KDPA",
    "bank": "CBK;NPS-Act;KDPA",
    "fmcg": "KDPA;TISAX",
    "telecom": "CA-Kenya;KICA;KDPA",
}

CONTROLS = [
    ("A.5.1", "Organizational", "Information security policy framework", "Implemented", "", "Board-approved ISMS policy reviewed annually"),
    # ... keep all 93 control tuples here ...
]

def main():
    ap = argparse.ArgumentParser(description="Build 93-control ISO/IEC 27001:2022 SoA CSV")
    ap.add_argument("--sector", choices=SECTOR_DRIVERS.keys(), default="sacco")
    ap.add_argument("--out", default="data/soa.csv")
    args = ap.parse_args()

    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    driver = SECTOR_DRIVERS[args.sector]

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["control_id", "theme", "title", "applicable", "status", "risk_ids", "legal_driver", "justification"])
        for cid, theme, title, status, risks, just in CONTROLS:
            w.writerow([cid, theme, title, "Yes", status, risks, driver, just])

    print(f"Generated {len(CONTROLS)} descriptive Annex A controls for sector '{args.sector}' -> {out_path}")

if __name__ == "__main__":
    main()
