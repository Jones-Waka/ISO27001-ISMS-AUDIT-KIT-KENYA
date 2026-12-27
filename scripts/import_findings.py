#!/usr/bin/env python3
import argparse
import csv
import pathlib
import re
import sys

BAD_CAUSES = {"human error", "staff mistake", "user error", "negligence", "carelessness", ""}

def load_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def next_number(existing_rows, prefix):
    nums = [0]
    for r in existing_rows:
        m = re.match(rf"^{prefix}-(\d+)$", r.get("nc_id", "").strip())
        if m:
            nums.append(int(m.group(1)))
    return max(nums) + 1

def main():
    ap = argparse.ArgumentParser(description="Validate and import internal audit findings into nc_log.csv")
    ap.add_argument("input_csv", help="CSV containing grade, clause_or_control, finding, root_cause, corrective_action, due_date, risk_id")
    ap.add_argument("--kit", default="data", help="Directory containing soa.csv, risks.csv, and nc_log.csv")
    ap.add_argument("--source", default="IA-2027-01", help="Audit source tag")
    ap.add_argument("--append", action="store_true", help="Append validated rows directly to kit nc_log.csv")
    ap.add_argument("--out", help="Write validated output to a separate CSV file")
    args = ap.parse_args()

    kit = pathlib.Path(args.kit)
    soa = {r["control_id"]: r for r in load_csv(kit / "soa.csv")}
    risks = {r["risk_id"]: r for r in load_csv(kit / "risks.csv")}
    nc_path = kit / "nc_log.csv"
    existing = load_csv(nc_path) if nc_path.exists() else []
    incoming = load_csv(args.input_csv)

    nc_seq = next_number(existing, "NC")
    ofi_seq = next_number(existing, "OFI")
    errors = []
    imported = []

    for idx, row in enumerate(incoming, start=1):
        grade = row.get("grade", "").strip()
        ref = row.get("clause_or_control", "").strip()
        finding = row.get("finding", "").strip()
        risk_id = row.get("risk_id", "").strip()
        root_cause = row.get("root_cause", "").strip()
        capa = row.get("corrective_action", "").strip()
        due = row.get("due_date", "").strip()

        if grade not in {"Major", "Minor", "OFI"}:
            errors.append(f"Row {idx}: invalid grade '{grade}' (must be Major, Minor, or OFI)")
        if not re.match(r"^([4-9]|10)(\.\d+)*$|^A\.[5-8]\.\d+$", ref):
            errors.append(f"Row {idx}: invalid ISO 27001:2022 clause or Annex A control '{ref}'")
        elif ref.startswith("A.") and ref not in soa:
            errors.append(f"Row {idx}: unknown Annex A control '{ref}'")
        if risk_id and risk_id not in risks:
            errors.append(f"Row {idx}: unknown risk_id '{risk_id}'")
        if not finding:
            errors.append(f"Row {idx}: missing finding description")
        if grade in {"Major", "Minor"} and root_cause.lower() in BAD_CAUSES:
            errors.append(f"Row {idx}: generic or missing root_cause '{root_cause}' rejected; specify systemic control gap")

        if grade == "OFI":
            new_id = f"OFI-{ofi_seq:02d}"
            ofi_seq += 1
        else:
            new_id = f"NC-{nc_seq:02d}"
            nc_seq += 1

        imported.append({
            "nc_id": new_id,
            "grade": grade,
            "clause_or_control": ref,
            "risk_id": risk_id,
            "finding": f"[{args.source}] {finding}",
            "corrective_action": capa or "Pending CAPA owner assignment",
            "due_date": due or "TBD",
            "status": "Open",
        })

    if errors:
        print("\n".join(errors), file=sys.stderr)
        sys.exit(1)

    fieldnames = ["nc_id", "grade", "clause_or_control", "risk_id", "finding", "corrective_action", "due_date", "status"]
    if args.append:
        with open(nc_path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            w.writerows(existing + imported)
        print(f"Appended {len(imported)} validated findings to {nc_path}")
    elif args.out:
        with open(args.out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            w.writerows(imported)
        print(f"Wrote {len(imported)} validated findings to {args.out}")
    else:
        print(f"Validation passed for {len(imported)} findings (use --append or --out to save).")

if __name__ == "__main__":
    main()
