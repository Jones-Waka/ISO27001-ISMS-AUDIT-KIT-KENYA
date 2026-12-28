[![ISMS Integrity CI](https://github.com/Jones-Waka/ISO27001-ISMS-AUDIT-KIT-KENYA/actions/workflows/isms-ci.yml/badge.svg)](https://github.com/Jones-Waka/ISO27001-ISMS-AUDIT-KIT-KENYA/actions/workflows/isms-ci.yml)

# ISO/IEC 27001:2022 ISMS & First-Time Internal Audit Kit (Kenya)

> **TL;DR — Compliance-as-Code Reference Kit:** An open-source ISO/IEC 27001:2022 (incl. Amendment 1:2024) ISMS and first-time internal audit toolkit for **SACCOs, Fintechs, Banks, FMCG, and Telecom** firms in Kenya & East Africa. Maps all **93 Annex A controls** to **KDPA (2019), SASRA, CBK, and CA Kenya** statutes with automated Python integrity validation and unit tests.

## 1. End-to-End Traceability Model

```mermaid
flowchart LR
    A[Clause 4: Scope & Laws] --> B[Assets, Risks & RTP]
    B --> C[93-Control SoA]
    C --> D[Recurring Audit & IA-01]
    D --> E[Findings & CAPA Log]
    E -->|Updates Controls & Risks| B
    D --> F[Clause 9.3 Mgmt Review]
    F -->|Stage 1 Gate| A
```

## 2. Repository Structure
* **[data/](./data/)**: Relational ISMS tables (`assets.csv`, `risks.csv`, `rtp.csv`, `objectives.csv`, `interested_parties.csv`, `document_control.csv`, 93-control `soa.csv`, and `nc_log.csv`).
* **[docs/](./docs/)**: **[Clause 4 Context & Scope](./docs/01-context-and-scope.md)**, Stage 1 checklist, Clause 9.3 Management Review, **[Audit SOP](./docs/04-end-to-end-audit-process.md)**, **[5×5 Risk Methodology](./docs/05-risk-assessment-methodology.md)**, **[Operational Registers](./docs/06-isms-operations-and-evidence-register.md)**, **[BIA & DR Summary](./docs/07-bia-and-dr-test-summary.md)**, **[Clause 6.2 Objectives](./docs/08-clause62-objectives-kpi-register.md)**, and **[Clauses 7.2–7.3 Competence & Awareness](./docs/09-clause72-73-competence-and-awareness.md)**.
* **[04-policies/](./04-policies/)**: Stage 1 policy & procedure suite (Master InfoSec, Access/PAM, 72-hr ODPC Breach SOP, AI/AUP, KDPA DPIA/RoPA, & **[Operational Technical Procedures Runbook](./04-policies/06-operational-procedures-runbook.md)**).
* **[05-internal-audit/](./05-internal-audit/)**: ISO 19011 checklist, `IA-2027-01` report, 5-Whys CAPA tracker, **[3-Year Recurring Audit Programme](./05-internal-audit/04-recurring-audit-programme.md)**, and **`audit_schedule.csv`** (auditor independence & rotation).
* **[scripts/](./scripts/) & [tests/](./tests/)**: Python CLI tools (`init_engagement.py`, `build_soa.py`, `import_findings.py`, `check_isms.py`, `audit_summary.py`) backed by automated `unittest` coverage ([`CHANGELOG.md`](./CHANGELOG.md)).

## 3. CLI Quickstart
Run the end-to-end consulting and internal audit workflow from the repository root:

```bash
# 1. Scaffold a new client engagement (sacco | fintech | bank | fmcg | telecom)
python3 scripts/init_engagement.py --client "Savanna Fintech Ltd" --sector fintech --dest /tmp/client-kit

# 2. Generate the 93-control Annex A SoA and sync bidirectional risk links
python3 scripts/build_soa.py --sector fintech --template data/soa.csv --risks /tmp/client-kit/risks.csv --out /tmp/client-kit/soa.csv

# 3. Validate and import internal audit findings (rejects generic root causes)
python3 scripts/import_findings.py 05-internal-audit/sample_incoming_findings.csv --kit /tmp/client-kit --source IA-2027-01 --append

# 4. Run full bidirectional referential-integrity validation across the ISMS kit
python3 scripts/check_isms.py --dir data

# 5. Generate an executive Stage 1 Readiness & KPI Scorecard
python3 scripts/audit_summary.py --dir data

# 6. Run automated integrity & negative-validation unit tests
python3 -m unittest discover -s tests
```

## 4. Practitioner FAQ
* **How does this kit prevent Stage 1 audit failures?** `scripts/check_isms.py` runs in GitHub Actions to verify bidirectional links across assets, risks, residual risk sign-offs (`Clause 6.1.3 f`), Clause 6.2 objectives, document approvals (`Clause 7.5`), auditor rotation (`Clause 9.2`), and all 93 Annex A controls.
* **How does it adapt to different sectors?** Passing `--sector` (`sacco`, `fintech`, `bank`, `fmcg`, `telecom`) applies sector-specific Kenyan legal baselines and starter risk profiles automatically.

## 5. Scope & Disclaimer
This open-source repository provides a **compliance-as-code reference architecture and automated workpaper validation engine** for ISO/IEC 27001:2022 readiness and internal audits. It is not an accredited certification by itself and does not constitute formal legal advice; organizations must tailor control justifications, operational procedures, and statutory mappings to their specific certified scope.
