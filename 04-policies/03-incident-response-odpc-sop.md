# Incident Response & ODPC Breach Reporting SOP

**Document ID:** `ISMS-SOP-IR-01` | **ISO/IEC 27001:2022:** `A.5.24–A.5.28` | **Statute:** KDPA (2019) Sec. 43

## 1. Severity Triage & Containment SLAs
- **P1 (Critical — Core Outage / Active Breach / Ransomware):** Escalate immediately to Incident Commander and CISO/ICT Lead; contain within **1 hour**; target MTTR **< 2 hours**.
- **P2 (High — Confirmed Malware / Unauthorized Access Attempt):** Contain within **4 hours**; preserve volatile memory and SIEM logs under chain-of-custody (`CMCA 2018`).
- ## Statutory Triage Gate: Section 43(1) DPA 2019 ("Real Risk of Harm" Assessment)
Before triggering the 72-hour ODPC breach notification clock under **Section 43(1) of the Data Protection Act, 2019** (and Regulation 40 of the Data Protection General Regulations, 2021), the **Data Protection Officer (DPO)** and **InfoSec Lead** must execute a documented **Risk-of-Harm Assessment**:
1. **Notification Mandatory (Within 72 Hours of Discovery):** Triggered *only* when the unauthorized access, loss, or disclosure poses a **real risk of harm** to data subjects (including exposure of unencrypted National IDs, financial/ledger records, credentials, or **sensitive personal data** such as biometric templates or health records).
2. **Data Subject Notification (`Section 43(1)(b)`):** If the breach creates a **high risk** to the rights and freedoms of individuals, affected data subjects must also be notified in writing without undue delay unless strong encryption/anonymization (`A.8.24`) renders the compromised data unintelligible.
3. **Internal Breach Register Only (`Section 43(4)`):** Confirmed incidents with **no real risk of harm** (e.g., loss of an AES-256 encrypted laptop with verified remote wipe and zero credential compromise) are logged in the internal Incident & Breach Register with documented triage rationale rather than reported to the ODPC.


## 2. Statutory Breach Notification Workflow (Kenya)
1. **0–24 Hours (Internal Assessment):** ICT/InfoSec and the **Data Protection Officer (DPO)** determine whether personal or biometric data was compromised.
2. **Within 72 Hours (ODPC Notification):** Where a breach poses a real risk of harm to data subjects, the DPO submits formal breach notification to the **Office of the Data Protection Commissioner (ODPC)** within **72 hours** of awareness (alongside **CBK / SASRA / CA** notifications where sector rules apply).
3. **Without Undue Delay (Data Subjects):** Notify affected individuals with clear mitigation guidance unless statutory exemptions apply.
