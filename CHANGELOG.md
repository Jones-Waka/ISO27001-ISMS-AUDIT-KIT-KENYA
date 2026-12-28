# Changelog

All notable structural, governance, and validation updates to **ISO27001-ISMS-AUDIT-KIT-KENYA** are documented here.

## - 2026-12-28
### Added
- **Clause 4.2 & 4.3 Governance:** Added `data/interested_parties.csv` and `docs/01-isms-scope-statement.md` defining physical/cloud boundaries and zero-exclusion rationale.
- **Clause 7.5 Document Control:** Added `data/document_control.csv` tracking versions, executive approvers, effective dates, and annual review cycles.
- **Clause 9.2 Recurring Audit Programme:** Added `05-internal-audit/audit_schedule.csv` enforcing multi-year Annex A rotation and ISO 19011 auditor independence.
- **Technical Procedures Runbook:** Added `04-policies/06-operational-procedures-runbook.md` covering patching (`A.8.8`), cryptographic key lifecycle (`A.8.24`), change/SDLC (`A.8.32`), and backup/DR drills (`A.8.13`).
- **Automated Test Suite:** Added `tests/test_isms.py` testing positive and negative validation scenarios in GitHub Actions CI.

## - 2026-12-27
### Added
- Initial release with 93-control Annex A SoA (`data/soa.csv`), 5×5 Risk Register, Clause 6.1.3(f) Risk Treatment Plan, Stage 1 policy suite, ISO 19011 audit workpapers, and Python CLI tools.
