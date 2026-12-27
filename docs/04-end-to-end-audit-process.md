# End-to-End ISO/IEC 27001:2022 Internal & External Audit Process

**Document ID:** `ISMS-SOP-AUD-01` | **Standards:** ISO/IEC 27001:2022 (incl. Amd 1:2024), ISO 19011:2018, ISO/IEC 17021-1  
**Applicable Sectors:** SACCOs, Fintechs, Commercial Banks, FMCG, Telecommunications (Kenya & East Africa)

---

## 1. End-to-End Certification Audit Roadmap

```mermaid
flowchart TD
    classDef phase1 fill:#1e3a8a,stroke:#60a5fa,stroke-width:2px,color:#ffffff
    classDef phase2 fill:#0f766e,stroke:#2dd4bf,stroke-width:2px,color:#ffffff
    classDef phase3 fill:#6d28d9,stroke:#a78bfa,stroke-width:2px,color:#ffffff
    classDef phase4 fill:#065f46,stroke:#34d399,stroke-width:2px,color:#ffffff

    subgraph P1["Phase 1: Internal Audit (ISO 19011 / Clause 9.2)"]
        A1["1. Audit Program & Charter"]:::phase1 --> A2["2. Independence & Sampling Plan"]:::phase1
        A2 --> A3["3. Fieldwork & Evidence Testing"]:::phase1
        A3 --> A4["4. Audit Report & NC Grading"]:::phase1
    end

    subgraph P2["Phase 2: CAPA & Mgmt Review (Clauses 9.3 & 10.2)"]
        B1["5. 5-Whys Root Cause & CAPA"]:::phase2 --> B2["6. Auditor Verification of Closure"]:::phase2
        B2 --> B3["7. Clause 9.3 Management Review"]:::phase2
    end

    subgraph P3["Phase 3: External Certification Audit (ISO 17021)"]
        C1["8. Stage 1 Audit (Documentation)"]:::phase3 --> C2["9. Stage 1 Gap Closure (30-60d)"]:::phase3
        C2 --> C3["10. Stage 2 Audit (Operational Proof)"]:::phase3
        C3 --> C4["11. External NC Closure (90d Max)"]:::phase3
    end

    subgraph P4["Phase 4: Certification & Surveillance"]
        D1["12. ISO/IEC 27001 Certificate Issued"]:::phase4 --> D2["13. Annual Surveillance (Yr 1 & 2)"]:::phase4
    end

    A4 --> B1
    B3 --> C1
    C4 --> D1
```

---

## 2. Part A: Internal Audit Execution Process (ISO 19011 & Clause 9.2)

For a **first-time certification**, the organization must complete at least **one full internal audit cycle** covering all ISMS clauses (`4.1`–`10.2`) and sampled Annex A controls, followed by a Management Review, before booking Stage 1.

### Step 1: Audit Program & Independence Gate (T-30 Days)
* **Audit Charter & Scope:** Define audit criteria (ISO/IEC 27001:2022 + sector regulations such as **KDPA 2019**, **SASRA**, **CBK**, or **CA Kenya**) and locations (Head Office, regional branches, cloud environments).
* **Strict Auditor Independence:** Under **ISO 19011 Clause 4(e)**, internal ICT or security staff **cannot audit their own work**. Assign an independent external GRC consultant or cross-functional peer auditor to test firewall rules, PAM, and access reviews.
* **Pre-Audit Integrity Check:** Run `python3 scripts/check_isms.py --dir data` to verify zero broken links across `assets.csv`, `risks.csv`, and the 93-control `soa.csv`.

### Step 2: Audit Plan & Sampling Schedule (T-14 Days)
* Issue the **Audit Plan** detailing exact timestamps, process owners, and required evidence artifacts.
* **Risk-Based Sampling Rule:** Sample 100% of High/Critical risks (`score >= 15`), 100% of regulatory controls (`KDPA`, `SASRA`, `CBK`), and at least 20% of regional branch physical/network sites.

### Step 3: Opening Meeting & Fieldwork Execution (Audit Days 1–4)
* **Opening Meeting (30 mins):** Confirm scope, confidentiality, grading definitions (`Major NC`, `Minor NC`, `OFI`), and daily wrap-up cadence.
* **Three-Point Evidence Triangulation:** For every sampled control, auditors verify:
  1. **Design (Policy/SOP):** Does a documented, approved rule exist?
  2. **Implementation (Technical Config):** Is the control active on FortiGate, Active Directory, AWS, or core banking?
  3. **Operation (Logs & Records):** Has it operated consistently over the past 3+ months (e.g., quarterly access reviews, monthly backup restore logs, SIEM alerts)?
* **CLI Validation:** Import raw audit notes using `python3 scripts/import_findings.py` to enforce valid clause/control citations and reject shallow root causes (`"human error"`).

### Step 4: Grading Criteria & Closing Meeting (Audit Day 5)
* **Major Nonconformity (`Major NC`):** Total absence of a mandatory ISO clause/control, systemic breakdown, or unmitigated statutory violation (e.g., shared unlogged DBA passwords, missing ODPC breach workflow). *Blocks external certification until closed.*
* **Minor Nonconformity (`Minor NC`):** Isolated lapse in an otherwise functioning control (e.g., 2 of 40 sampled leavers revoked in 4 hours instead of the 15-minute SLA).
* **Opportunity for Improvement (`OFI`):** Control meets minimum requirements today but carries future drift risk.

### Step 5: CAPA Execution & Clause 9.3 Management Review (T+15 to T+30 Days)
1. **5-Whys Root Cause Analysis:** Process owners document systemic root causes in `05-internal-audit/03-capa-tracker.csv`.
2. **Evidence-Based Closure:** Lead Auditor inspects technical proof (screenshots, exported logs, updated SOPs) before marking `nc_log.csv` rows `Closed`.
3. **Management Review (`Clause 9.3`):** Executive leadership formally reviews internal audit results, residual risk acceptance, and KPI trends (`03-management-review-template.md`) and signs off on **Stage 1 Readiness**.

---

## 3. Part B: External Certification Audit Process (ISO/IEC 17021)

Conducted by an accredited Certification Body (e.g., BSI, SGS, Bureau Veritas, TÜV, PECB) in two mandatory stages:

### Stage 1 Audit: Documentation & Design Readiness (1–2 Days)
* **Objective:** Verify that the ISMS documentation meets ISO/IEC 27001:2022 requirements on paper and that internal audit (`Clause 9.2`) and Management Review (`Clause 9.3`) have been completed.
* **Key Artifacts Inspected:**
  * ISMS Scope (`Clause 4.3`) & Amendment 1:2024 climate change assessment (`Clause 4.1`).
  * Information Security Policy (`Clause 5.2`) & Risk Methodology (`Clause 6.1.2`).
  * Risk Register, Risk Treatment Plan, and **93-Control Statement of Applicability (`Clause 6.1.3 d`)**.
  * Completed Internal Audit Report (`IA-2027-01`) and signed Management Review minutes.
* **Outcome:** Certification Body issues a **Stage 1 Report** flagging any **Areas of Concern (AoCs)** that must be resolved within **30–60 days** before Stage 2 begins.

### Stage 2 Audit: Operational Effectiveness & Site Sampling (3–5+ Days)
* **Objective:** Verify that the documented ISMS is actively operating in practice across Head Office, sampled regional branches, and cloud/data center environments.
* **Typical Stage 2 Audit Activities:**
  * **Live Screen-Shares & Configuration Walkthroughs:** FortiGate firewall rulebases, Wazuh/Sentinel SIEM correlation alerts, AD/Entra ID MFA & JML logs, AWS IAM/KMS encryption, and backup restore logs.
  * **Physical & Branch Walkthroughs:** Biometric server room access, CCTV retention, visitor logs, clear-desk compliance, and UPS/generator maintenance records.
  * **Staff Interviews:** Random interviews with HR, Finance, IT Ops, Developers, and Branch Tellers to verify security awareness (`Clause 7.3`) and incident reporting knowledge.
* **Handling External Findings:**
  * **Zero Major NCs:** Lead Auditor recommends immediate certification.
  * **Major NC Raised:** Organization has up to **90 days** to submit root-cause evidence and undergo a targeted follow-up verification audit before certificate issuance.
  * **Minor NCs Raised:** Organization submits a **Corrective Action Plan (CAP)** within **15–30 days**; implementation is verified at the Year 1 Surveillance Audit.

---

## 4. Post-Certification 3-Year Cycle
* **Year 0:** Initial Certification Audit (Stage 1 + Stage 2) -> **3-Year ISO/IEC 27001:2022 Certificate Issued**.
* **Year 1 & Year 2:** Annual **Surveillance Audits** (mandatory clauses + rotated Annex A controls + closure verification of prior Minor NCs).
* **Year 3:** Full **Recertification Audit** prior to certificate expiry.
