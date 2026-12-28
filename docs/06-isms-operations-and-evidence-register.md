# ISMS Operational Registers: Document Control, KPIs, Awareness & Supplier Governance

**Document ID:** `ISMS-REG-OPS-01` | **Standards:** ISO/IEC 27001:2022 (Clauses 7.2, 7.3, 7.5, 9.1 & Annex A.5.19–A.5.22), ISO 19011  
**Regulatory Alignment:** Kenya Data Protection Act (KDPA, 2019 — Data Processor Agreements), SASRA, CBK, CA Kenya

---

## 1. Master Document Control Register (Clause 7.5)
External certification auditors sample mandatory documents to verify formal executive approval, version control, and annual review adherence prior to Stage 1.

| Doc ID | Document Title | Owner | Approver | Version | Effective Date | Next Review |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| `ISMS-POL-01` | Master Information Security Policy (`Clause 5.2`) | ISMS Lead | CEO / Board | `1.0` | 2026-11-01 | 2027-11-01 |
| `ISMS-POL-02` | Access Control & Privileged Access Policy (`A.5.15`, `A.8.2`) | Head of ICT | ISMS Lead | `1.0` | 2026-11-01 | 2027-11-01 |
| `ISMS-SOP-03` | Incident Response & 72-Hour ODPC Breach SOP (`A.5.24`) | InfoSec / DPO | CEO | `1.0` | 2026-11-01 | 2027-11-01 |
| `ISMS-POL-04` | Acceptable Use & Generative AI Policy (`A.5.10`, `ISO 42001`) | InfoSec Lead | Executive Committee | `1.0` | 2026-11-01 | 2027-11-01 |
| `ISMS-METH-01` | 5×5 Risk Assessment & Treatment Methodology (`Clause 6.1.2`) | Risk Manager | Board Risk Committee | `1.0` | 2026-11-01 | 2027-11-01 |
| `ISMS-SOA-01` | 93-Control Statement of Applicability (`data/soa.csv`) | ISMS Lead | CEO / Managing Director | `1.0` | 2026-12-15 | 2027-12-15 |

---

## 2. Security Performance & Measurement Register (Clause 9.1)
Defines *what* is monitored, *how* it is measured, *frequency*, and *accountable owners* to demonstrate continual ISMS effectiveness.

| KPI ID | Control / Clause | Metric Description | Target Threshold | Data Source / Tooling | Frequency | Owner |
| :--- | :--- | :--- | :---: | :--- | :---: | :--- |
| `KPI-01` | `A.5.18` | Terminated staff & biometric access revocation time | **< 15 Minutes** | Freshdesk JML tickets + AD/Entra logs | Monthly | Head of ICT |
| `KPI-02` | `A.8.8` | Critical vulnerability remediation (`CVSS >= 9.0`) | **< 72 Hours** | Vulnerability scanner + RMM patch logs | Monthly | Security Ops |
| `KPI-03` | `A.8.13` | Off-site backup integrity & restore drill success rate | **100% Pass** | Backup console + monthly restore sign-off | Monthly | Infra Lead |
| `KPI-04` | `A.8.15–16` | Critical SIEM alert triage & escalation SLA (`P1`) | **< 30 Minutes** | Wazuh SIEM + Freshdesk incident queue | Monthly | SOC / InfoSec |
| `KPI-05` | `A.8.14` | Core branch & banking/ERP availability | **≥ 99.95%** | FortiGate SD-WAN + Zabbix/SolarWinds | Monthly | Network Lead |
| `KPI-06` | `Clause 7.3` | Staff security awareness & policy sign-off completion | **≥ 98% Staff** | HR LMS records + signed policy attestations | Quarterly | HR & InfoSec |

---

## 3. Competence, Awareness & Training Evidence Log (Clauses 7.2–7.3)
* **Onboarding Gate:** 100% of new joiners complete Information Security & KDPA Data Privacy induction and sign the Acceptable Use Policy before receiving production credentials.
* **Annual Refresher & Phishing Simulations:** Quarterly simulated phishing campaigns tracked with mandatory targeted coaching for repeat clickers (`click rate target < 5%`).
* **Specialized Role Competence (`Clause 7.2`):** Verified certifications and training records maintained for DBAs, Firewall/Cloud Engineers, DPO, and Internal Auditors (`ISO 19011`).

---

## 4. Critical Supplier & KDPA Data Processor Register (Annex A.5.19–A.5.22)
Tracks third-party vendors handling Restricted/Confidential data, verifying signed **KDPA Data Processing Agreements (DPAs)** and independent assurance reports.

| Vendor ID | Supplier / Service | Data / Access Scope | KDPA DPA Signed | Assurance Evidence | Review Cadence |
| :--- | :--- | :--- | :---: | :--- | :---: |
| `VND-01` | Cloud Infrastructure Provider (AWS) | Encrypted production VMs, DBs, & S3 backups | Yes (AWS DPA) | ISO 27001 & SOC 2 Type 2 (AWS Artifact) | Annual |
| `VND-02` | Core Banking / ERP Vendor | Application support & schema updates | Yes | Signed NDA, PAM-only remote access, SLA | Annual |
| `VND-03` | Primary & Secondary Fiber ISPs | Branch MPLS / IPsec WAN connectivity | Yes | Dual-ISP SLA (99.95%), encrypted tunnels | Semi-Annual |
| `VND-04` | Mobile Money / SMS Aggregator | Customer OTP & transaction notifications | Yes | CA Kenya license, TLS 1.3 API, security audit | Annual |

---

## 5. ISO 19011 Audit Trail & 3-Year Sampling Governance
* **Opening & Closing Meeting Records:** Every internal audit (`IA-2027-01`) retains dated attendance rosters, confirmed scope notes, and Closing Meeting acknowledgment signatures from process owners.
* **3-Year Full Annex A Coverage:** All **93 Annex A controls** are audited over the 3-year certification cycle—100% of High/Critical risk controls (`score >= 10`) and statutory controls (`KDPA`, `SASRA`, `CBK`, `CA`) are sampled annually, while Low/Medium controls rotate across Year 1 and Year 2 surveillance cycles.
