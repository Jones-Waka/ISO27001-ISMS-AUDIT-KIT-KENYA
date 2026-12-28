# Third-Party & ICT Supplier Security Policy

**Document ID:** `DOC-11` | **Clause / Controls:** `A.5.19`, `A.5.20`, `A.5.21`, `A.5.22`, `A.5.23`  
**Version:** `1.0` | **Owner:** Head of ICT & Procurement | **Approved By:** CEO / Managing Director | **Effective Date:** `2026-12-28`

---

## 1. Purpose & Tiering (`A.5.19`)
This policy governs information security risks across third-party suppliers, cloud service providers, and outsourced developers (`A.8.30`). All suppliers are tiered prior to onboarding:
* **Tier 1 (Critical):** Access to Restricted PII, core production systems, or cloud hosting (AWS, core banking, SMS/mobile money aggregators).
* **Tier 2 (Moderate):** Access to Internal systems or non-sensitive SaaS platforms.
* **Tier 3 (Low):** No logical or physical access to organizational data.

## 2. Contractual Security & KDPA Clauses (`A.5.20`)
No Tier 1 or Tier 2 vendor may be onboarded without:
1. A signed **KDPA (2019) Data Processing Agreement (DPA)** defining lawful instructions, cross-border transfer safeguards (`KDPA Section 48`), and **< 24-hour** vendor-to-client breach notification.
2. Right-to-audit clauses, Confidentiality/NDA agreements (`A.6.6`), and defined RTO/RPO service level agreements (SLAs).

## 3. Cloud Services & Supply Chain Governance (`A.5.21`, `A.5.23`)
* **Shared Responsibility Matrix (`A.5.23`):** Cloud deployments must document provider vs. customer security controls, enforce MFA/IAM least privilege, and restrict data residency to approved regions.
* **Sub-Processor & Supply Chain Mapping (`A.5.21`):** Tier 1 vendors must disclose fourth-party sub-processors and critical open-source/software dependencies.

## 4. Ongoing Monitoring & Offboarding (`A.5.22`)
* **Annual Assurance Review:** Tier 1 suppliers undergo annual reviews of independent SOC 2 Type 2 / ISO 27001 certificates, SLA performance, and PAM remote access logs (`docs/06-isms-operations-and-evidence-register.md`).
* **Supplier Offboarding:** Upon contract termination, all VPN/PAM credentials are revoked within **< 15 minutes** and a signed **Certificate of Data Destruction** is obtained within **14 days**.
