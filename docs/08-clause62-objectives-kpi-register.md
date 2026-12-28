# Clause 6.2: Information Security Objectives & KPI Register

**Document ID:** `ISMS-REG-OBJ-01` | **Standard:** ISO/IEC 27001:2022 Clause 6.2 & 9.1  
**Governance Rules:**
1. Every objective must link to at least one assessed risk in `data/risks.csv` (enforced by `scripts/check_isms.py`).
2. Every KPI must specify a concrete, auditable data source (no `"TBD"` entries permitted).
3. Objectives are reviewed at every quarterly **Clause 9.3 Management Review** and updated or retired based on residual risk shifts.

## 2027 Information Security Objectives Register (`data/objectives.csv`)

| ID | Objective | Linked Risk(s) | KPI / Metric | Target | Data Source | Freq | Owner | Next Review | Status |
| :--- | :--- | :---: | :--- | :---: | :--- | :---: | :--- | :---: | :--- |
| **`OBJ-01`** | Eliminate unauthorized privileged DB access | `RSK-01` | PAM-monitored DBA session coverage | **100%** | PAM Vault & Wazuh SIEM logs | Monthly | Head of ICT | 2027-03-28 | In Progress |
| **`OBJ-02`** | Protect member PII across digital & UAT channels | `RSK-02` | Unmasked PII records in staging/UAT | **0** | Automated schema scan & DPO audit | Monthly | DPO / Digital Lead | 2027-03-28 | In Progress |
| **`OBJ-03`** | Guarantee ransomware backup recoverability | `RSK-03` | Monthly off-site backup restore pass rate | **100%** | Backup console & restore drill sign-off | Monthly | Infra Lead | 2027-03-28 | On Track |
| **`OBJ-04`** | Maintain workforce security & KDPA awareness | `RSK-01`, `RSK-02` | Staff completion & phishing click rate | **100% / <5%** | HR LMS & phishing simulation report | Quarterly | HR & InfoSec Lead | 2027-03-28 | On Track |
