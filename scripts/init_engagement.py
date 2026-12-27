#!/usr/bin/env python3
import argparse
import csv
import pathlib

SECTOR_LAWS = {
    "sacco": "SASRA ICT Risk Guidelines; KDPA 2019; ODPC Rules",
    "fintech": "CBK NPS Act; PCI DSS v4.0.1; KDPA 2019",
    "bank": "CBK Prudential Guidelines; NPS Act; KDPA 2019",
    "fmcg": "KDPA 2019; TISAX Supply Chain; OSHA",
    "telecom": "CA Kenya Cyber Guidelines; KICA; KDPA 2019",
}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--client", required=True)
    p.add_argument("--sector", choices=SECTOR_LAWS.keys(), required=True)
    p.add_argument("--dest", required=True)
    args = p.parse_args()
    out = pathlib.Path(args.dest)
    out.mkdir(parents=True, exist_ok=True)
    (out / "engagement.md").write_text(
        f"# ISMS Audit Scope: {args.client}\n"
        f"- Sector: {args.sector.upper()}\n"
        f"- Legal Baseline: {SECTOR_LAWS[args.sector]}\n"
        f"- Audit Type: First-Time Stage 1 Readiness Audit\n",
        encoding="utf-8",
    )
    with open(out / "risks.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["risk_id", "title", "asset_ids", "likelihood", "impact", "score", "control_ids"])
    print(f"Initialized {args.sector} engagement for {args.client} in {out}")


if __name__ == "__main__":
    main()

