# KDPA (2019) Record of Processing Activities (RoPA) & DPIA Template

**Document ID:** `ISMS-TEMP-KDPA-01` | **Standards:** ISO/IEC 27001:2022 (`A.5.34`, `A.8.10`, `A.8.11`), Kenya Data Protection Act (2019)

---

## 1. Record of Processing Activities (RoPA — KDPA Section 23)

| Process ID | Business Activity | Data Subjects | Personal & Sensitive Data Categories | Lawful Basis | Retention Period | Linked Controls |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `ROPA-01` | Customer / Member Onboarding & KYC | Customers / Members | Full name, National ID, KRA PIN, phone, selfie/biometric KYC | Statutory Obligation & Contract | 7 Years post-account closure | `A.5.34`, `A.8.24` |
| `ROPA-02` | Mobile Lending & Credit Scoring | Loan Applicants | M-Pesa/bank statements, loan history, device metadata | Explicit Consent & Contract | 7 Years (CBK/SASRA rule) | `A.5.34`, `A.8.11` |
| `ROPA-03` | Staff Biometric Access & Payroll | Employees & Contractors | Fingerprint/facial templates, bank details, NHIF/NSSF | Employment Contract & Legal Duty | Duration of employment + 7 yrs | `A.7.1`, `A.8.22` |

---

## 2. Data Protection Impact Assessment (DPIA — KDPA Section 31)

### A. DPIA Screening Triggers (Mandatory if any apply)
* [x] Systematic profiling or automated credit/employment decision-making.
* [x] Processing **sensitive personal data** (biometrics, health, children's data).
* [x] Large-scale CCTV or behavioral monitoring of public/branch premises.
* [x] Cross-border transfer of Kenyan personal data outside Kenya (`KDPA Section 48`).

### B. Necessity, Proportionality & Safeguard Evaluation
* **Data Minimization (`A.8.10`, `A.8.11`):** Staging/UAT databases must mask National IDs and phone numbers; biometric terminals store irreversible mathematical templates rather than raw images.
* **Security & Encryption (`A.8.24`):** TLS 1.3 in transit, AES-256 KMS encryption at rest, and dedicated VLAN segmentation (`A.8.22`) for biometric/CCTV terminals.
* **Data Subject Rights:** Documented workflow to fulfill access, rectification, and erasure requests within statutory ODPC timelines.

### C. DPO & Executive Sign-Off
* **Data Protection Officer (DPO) Recommendation:** Approved with mandatory UAT data masking (`CAPA-03`).
* **Risk Owner Sign-Off:** Head of ICT & InfoSec | **Review Cycle:** Annual or prior to major system change (`Clause 6.3`).
