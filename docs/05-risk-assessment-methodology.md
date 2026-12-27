# Clause 6.1.2: Information Security Risk Assessment & Treatment Methodology

**Document ID:** `ISMS-METH-RSK-01` | **Standards:** ISO/IEC 27001:2022 (Clause 6.1.2 & 6.1.3), ISO 31000  
**Regulatory Alignment:** Kenya Data Protection Act (KDPA, 2019), ODPC Breach Rules, SASRA, CBK Prudential Guidelines, CA Kenya

---

## 1. Purpose & Repeatable Evaluation Rule
To satisfy **ISO/IEC 27001:2022 Clause 6.1.2(a)**, all information security risks across Head Office, regional branches, and cloud environments are evaluated using a standardized **5×5 qualitative-quantitative scoring matrix**:

$$\text{Risk Score} = \text{Likelihood} \times \text{Impact} \quad (\text{Range: } 1 \text{ to } 25)$$

This formula is enforced programmatically by `scripts/check_isms.py` across `data/risks.csv` to ensure consistent, repeatable risk prioritization across audit cycles.

---

## 2. Likelihood & Impact Scoring Scales (1–5)

### A. Likelihood Scale (Probability of Occurrence)

| Score | Level | Operational Definition & Frequency Benchmark |
| :---: | :--- | :--- |
| **1** | **Rare** | May occur only in exceptional circumstances (< 1 occurrence in 5 years; < 5% probability). |
| **2** | **Unlikely** | Could occur at some time, but not expected under current controls (1 occurrence in 3–5 years; 5–25% probability). |
| **3** | **Possible** | Might occur at some time (1 occurrence every 1–2 years; 25–50% probability). |
| **4** | **Likely** | Will probably occur in most circumstances without control intervention (1–3 occurrences per year; 50–80% probability). |
| **5** | **Almost Certain** | Expected to occur frequently or continuously (> 3 occurrences per year; > 80% probability). |

### B. Impact Scale (Operational, Financial & Statutory Severity)

| Score | Level | Availability, Financial & Kenyan Regulatory Impact Criteria |
| :---: | :--- | :--- |
| **1** | **Negligible** | Localized inconvenience; < 1 hour system delay; zero PII or financial loss; no regulatory impact. |
| **2** | **Minor** | Single-department disruption (< 4 hours); minor internal SLA breach; negligible financial cost; no statutory breach. |
| **3** | **Moderate** | Single-branch or non-core outage (4–24 hours); contained internal data exposure; Minor internal audit nonconformity. |
| **4** | **Major** | Multi-branch or core service outage (> 24 hours); material financial/fraud loss; **reportable personal/biometric data breach to ODPC (72-hour rule)** or sector regulator (**CBK / SASRA / CA**). |
| **5** | **Catastrophic** | Total core platform failure exceeding maximum tolerable downtime; severe regulatory sanctions, fines, or license suspension; mass customer/member PII compromise. |

---

## 3. Visual 5×5 Risk Heat Matrix

| Likelihood \ Impact | **1 — Negligible** | **2 — Minor** | **3 — Moderate** | **4 — Major** | **5 — Catastrophic** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **5 — Almost Certain** | **5** (Medium) | **10** (High) | **15** (Critical) | **20** (Critical) | **25** (Critical) |
| **4 — Likely** | **4** (Low) | **8** (Medium) | **12** (High) | **16** (Critical) | **20** (Critical) |
| **3 — Possible** | **3** (Low) | **6** (Medium) | **9** (Medium) | **12** (High) | **15** (Critical) |
| **2 — Unlikely** | **2** (Low) | **4** (Low) | **6** (Medium) | **8** (Medium) | **10** (High) |
| **1 — Rare** | **1** (Low) | **2** (Low) | **3** (Low) | **4** (Low) | **5** (Medium) |

---

## 4. Risk Rating Tiers, Appetite & Mandatory Treatment SLAs

| Rating Tier | Score Range | Risk Appetite Status | Mandatory Treatment & Governance Action |
| :--- | :---: | :--- | :--- |
| **Low** | **1 – 4** | **Within Appetite** | **Accept / Monitor:** Manage through routine BAU operations; review annually during risk refresh. |
| **Medium** | **5 – 9** | **Conditional Appetite** | **Mitigate (Planned):** Assign risk owner and Annex A control(s); remediate within **60–90 days** via Risk Treatment Plan. |
| **High** | **10 – 14** | **Outside Appetite** | **Priority Mitigation:** Mandatory Annex A control mapping; remediate within **30 days**; requires **Head of ICT / InfoSec** approval. |
| **Critical** | **15 – 25** | **Unacceptable** | **Immediate Escalation:** Deploy interim containment within **72 hours**; open formal CAPA; requires **CEO / Board Risk Committee** sign-off for any residual risk acceptance. |

---

## 5. Worked Examples from Reference Risk Register (`data/risks.csv`)
* **`RSK-01` (Unauthorized privileged DB query on member accounts):** `Likelihood (4) × Impact (5) = 20` $\rightarrow$ **Critical**. Treated via `A.5.15` (RBAC) and `A.8.2` (Privileged Access Management).
* **`RSK-02` (Unencrypted member PII exposure on mobile API):** `Likelihood (3) × Impact (5) = 15` $\rightarrow$ **Critical**. Treated via `A.8.24` (Cryptography & Field-Level Encryption).
* **`RSK-03` (Backup ransomware encryption without offline copy):** `Likelihood (3) × Impact (5) = 15` $\rightarrow$ **Critical**. Treated via `A.8.13` (Immutable 3-2-1 Backups).
