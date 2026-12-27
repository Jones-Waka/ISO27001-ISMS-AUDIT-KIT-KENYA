# First-Time ISMS Internal Audit Report (`IA-2027-01`)

* **Client / Organization:** Umoja Capital SACCO Ltd (Nairobi Head Office + 4 Regional Branches)
* **Audit Criteria:** ISO/IEC 27001:2022 (incl. Amd 1:2024), SASRA ICT Risk Guidelines, Kenya Data Protection Act (KDPA, 2019)
* **Audit Window:** 12–16 January 2027 | **Lead Auditor:** Independent GRC & InfoSec Consultant

---

## 1. Executive Summary & Readiness Verdict
**Verdict: Conditional Readiness — Remediate `NC-01` and `NC-02` Prior to Stage 1 External Audit.**

Umoja Capital SACCO Ltd has established a well-structured ISMS covering all 93 Annex A controls, centralized SIEM logging, and immutable backups. However, **1 Major Nonconformity**, **1 Minor Nonconformity**, and **1 Opportunity for Improvement (OFI)** were identified during initial audit sampling and must be closed with verified evidence before engaging the external Certification Body for Stage 1.

## 2. Summary of Findings

| ID | Grade | Ref | Risk Link | Summary of Observation | Target Closure |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`NC-01`** | **Major** | `A.8.2` | `RSK-01` | Shared emergency DBA account on FOSA/BOSA core database lacked individual user attribution and MFA vault logging. | 2027-02-15 |
| **`NC-02`** | **Minor** | `9.2` | `RSK-01` | Internal ICT team self-audited firewall rule changes, violating ISO 19011 auditor independence requirements. | 2027-02-10 |
| **`OFI-01`** | **OFI** | `A.8.24` | `RSK-02` | Member National ID numbers were visible in plaintext inside the UAT staging environment. | 2027-02-28 |

## 3. Positive Conformity Highlights
* **Backup & Resilience (`A.8.13`, `A.8.14`):** Monthly restore drills and dual-ISP failover tests demonstrated full recovery within the 2-hour RTO.
* **Breach Notification Readiness (`A.5.24`):** Incident Response Plan explicitly embeds the 72-hour ODPC and SASRA reporting workflow.

## 4. Next Steps Toward Certification
1. **CAPA Execution:** Process owners submit root-cause analysis (5-Whys) and remediation evidence into `03-capa-tracker.csv`.
2. **Follow-Up Verification:** Lead auditor verifies closed CAPAs before **Clause 9.3 Management Review**.
3. **Stage 1 Submission:** Submit closed audit package, 93-control SoA, and Management Review minutes to the Certification Body.
