# Contributing & Peer Review Guidelines

Welcome to **ISO27001-ISMS-AUDIT-KIT-KENYA**!  
This repository is maintained as an open-source, *compliance-as-code* reference kit for **ISO/IEC 27001:2022 (incl. Amendment 1:2024)** implementations and first-time internal audits across **Kenya** (**SACCOs, Fintechs, Banks, FMCG, and Telecommunications**).

We actively invite **ISO/IEC 27001 Lead Auditors, CISAs, Data Protection Officers (DPOs), and GRC Practitioners** to peer-review, critique, and improve these templates and validation scripts.

---

## High-Value Peer Review & Contribution Areas
1. **Annex A Control Nuances (`data/soa.csv`):** Refining control justifications, implementation guidance, or sector applicability across Organizational (`A.5`), People (`A.6`), Physical (`A.7`), and Technological (`A.8`) themes.
2. **Kenyan & East African Statutory Mappings (`scripts/build_soa.py`, `docs/`):** Expanding regulatory cross-walks for **KDPA (2019) / ODPC**, **SASRA**, **CBK Prudential Guidelines**, **NPS Act**, **CA Kenya**, **CMCA (2018)**, or regional EAC frameworks (e.g., Uganda DPPA, Rwanda NCSA, Tanzania PDPA).
3. **ISO 19011 Audit Workpapers & CAPA Logic (`05-internal-audit/`, `scripts/import_findings.py`):** Enhancing sampling criteria, Stage 1/Stage 2 readiness checklists, and 5-Whys root-cause validation rules.
4. **Python CLI & CI/CD Integrity (`scripts/check_isms.py`):** Adding stricter automated checks for residual risk acceptance (`Clause 6.1.3 f`), overdue CAPAs, or multi-sector starter presets (`scripts/init_engagement.py`).

---

## How to Submit a Peer Review or Pull Request

### Option A: Open a Peer Review Issue (No Git Required)
1. Navigate to the **Issues** tab and click **New issue**.
2. Prefix your title with **`[Peer Review]`** (e.g., `[Peer Review] Clause 6.1.3(f) residual risk sign-off in rtp.csv`).
3. Cite the specific **ISO/IEC 27001:2022 clause**, **Annex A control**, or **Kenyan statutory section** and describe your recommended improvement.

### Option B: Submit a Pull Request
1. **Fork** the repository and create a descriptive feature branch (`git checkout -b peer-review/cbk-fintech-controls`).
2. Make your edits to the relevant CSV datasets, Markdown policies/SOPs, or Python scripts.
3. **Run the automated integrity validator locally** before pushing to ensure zero broken cross-references:
   ```bash
   python3 scripts/check_isms.py --dir data
   ```
4. Open a **Pull Request** against `main`—GitHub Actions (`ISMS Integrity CI`) will automatically validate all 93 Annex A controls and test all 5 industry presets (`sacco`, `fintech`, `bank`, `fmcg`, `telecom`).

---

## Sanitization & Confidentiality Rule
All company names, IP schemes, asset registers, and audit findings committed to this repository **must remain 100% synthetic and sanitized**. Never submit proprietary client data, real employee PII, or confidential audit reports.
