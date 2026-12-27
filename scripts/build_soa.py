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

def main():
    ap = argparse.ArgumentParser(description="Apply sector statutory drivers and sync risk links in SoA")
    ap.add_argument("--sector", choices=SECTOR_DRIVERS.keys(), default="sacco")
    ap.add_argument("--template", default="data/soa.csv")
    ap.add_argument("--risks", help="Optional client risks.csv to rebuild bidirectional control->risk links")
    ap.add_argument("--out", default="data/soa.csv")
    args = ap.parse_args()

    driver = SECTOR_DRIVERS[args.sector]
    with open(args.template, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    ctrl_to_risks = {}
    if args.risks:
        with open(args.risks, newline="", encoding="utf-8") as f:
            for risk in csv.DictReader(f):
                for cid in [c.strip() for c in risk["control_ids"].split(";") if c.strip()]:
                    ctrl_to_risks.setdefault(cid, []).append(risk["risk_id"])

    for r in rows:
        r["legal_driver"] = driver
        if args.risks:
            r["risk_ids"] = ";".join(ctrl_to_risks.get(r["control_id"], []))

    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["control_id", "theme", "title", "applicable", "status", "risk_ids", "legal_driver", "justification"]
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    print(f"Applied '{driver}' across {len(rows)} Annex A controls -> {out_path}")

if __name__ == "__main__":
    main()
