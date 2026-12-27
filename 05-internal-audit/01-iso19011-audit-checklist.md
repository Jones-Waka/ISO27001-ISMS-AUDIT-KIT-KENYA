# ISO 19011:2018 First-Time ISMS Internal Audit Checklist

**Audit ID:** `IA-2027-01` | **Standard:** ISO/IEC 27001:2022 (incl. Amd 1:2024) | **Audit Type:** Pre-Stage 1 Readiness

## 1. ISO 19011 Audit Principles & Sampling Rules
* **Independence (ISO 19011 Clause 4e):** Auditors must not evaluate systems, firewall policies, or access reviews they administer directly.
* **Evidence-Based Approach:** Every `Conform` rating requires verifiable artifacts (logs, exported configs, signed CAB tickets, HR records).

## 2. Management System Clauses (Clauses 4–10)

| Ref | Audit Requirement | Required Objective Evidence | Status |
| :--- | :--- | :--- | :--- |
| **4.1–4.2** | Internal/external issues, interested parties, and **Amendment 1:2024 climate change relevance** determined. | Context register, statutory list (KDPA, SASRA/CBK/CA), climate risk note. | Conform |
| **4.3–4.4** | ISMS boundaries, interfaces, and exclusions documented and approved. | Signed ISMS Scope Statement covering Head Office, branches, and cloud. | Conform |
| **5.1–5.3** | Top management commitment, published InfoSec Policy, and clear RACI roles. | Board-approved policy, signed RACI matrix, DPO appointment letter. | Conform |
| **6.1.2–6.1.3** | Repeatable 5×5 risk assessment, Risk Treatment Plan (RTP), and **93-control SoA**. | `risks.csv`, `soa.csv` (all 93 Annex A controls justified), risk owner sign-off. | Conform |
| **6.2** | Measurable information security objectives tracked with owners and deadlines. | Quarterly KPI scorecard (patching <72h, leaver revocation <15m, uptime ≥99.95%). | Conform |
| **7.2–7.5** | Staff competence, security awareness training, and version-controlled documents. | LMS training completion logs (>95%), document control register. | Conform |
| **8.1–8.3** | Operational planning, change control (CAB), and periodic risk re-assessment. | Signed CAB tickets, vendor due diligence files, RTP execution evidence. | Conform |
| **9.1–9.3** | KPI monitoring, independent internal audit (`9.2`), and Management Review (`9.3`). | SIEM/uptime metrics, `IA-2027-01` report, signed Clause 9.3 minutes. | Minor NC (`NC-02`) |
| **10.1–10.2** | Root-cause analysis (5-Whys) and verified closure of nonconformities. | `03-capa-tracker.csv` with root cause, action plan, and closure evidence. | In Progress |

## 3. Targeted Annex A & Kenyan Regulatory Sampling
* **`A.5.15 / A.8.2` (Access & PAM):** Inspect core banking DBA accounts, MFA enforcement, and quarterly access review sign-offs (**Major NC `NC-01`**).
* **`A.5.34 / A.8.10–8.11` (KDPA & PII):** Verify ODPC registration certificate, DPIA for biometric/mobile lending, and UAT data masking (**OFI `OFI-01`**).
* **`A.8.13 / A.8.14` (Backup & Continuity):** Verify immutable off-site backups, restore test logs, and dual-ISP/generator failover drills.
* **`A.8.15 / A.8.16` (SIEM Logging):** Inspect centralized log ingestion (FortiGate, AD, DBs, cloud) and NTP time sync (`A.8.17`).
