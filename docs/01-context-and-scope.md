# Clause 4: Organizational Context, Scope & Legal Register

**Document ID:** `DOC-01` | **Version:** `1.1` | **Approved By:** CEO / Managing Director | **Effective Date:** `2026-12-28`

---

## 1. Organizational Context & Interested Parties (Clauses 4.1–4.2)
* **Reference Entity:** Umoja Capital SACCO Ltd (Nairobi Head Office + 4 Regional Branches).
* **Primary Drivers:** First-time ISO/IEC 27001:2022 certification required by institutional partners and statutory compliance with **SASRA** and **KDPA (2019)**.
* **Interested Parties Traceability:** Internal and external stakeholders—including ODPC, SASRA/CBK/CA Kenya, members/customers, employees, Board leadership, and cloud sub-processors—are tracked with their requirements and linked risks in [`data/interested_parties.csv`](../data/interested_parties.csv).
* **Climate Change Assessment (Amendment 1:2024):** Grid power instability and regional flooding risks are assessed under physical continuity controls (`A.7.11`, `A.8.14`) with dual-ISP failover and generator/UPS redundancy.
* ISO/IEC 27001:2022/Amd 1:2024 Climate Action Compliance: Specifically addresses the two mandatory editorial additions introduced by Amendment 1:2024—evaluating climate change relevance under Clause 4.1 (grid power instability and regional flooding in Nairobi/branches) and tracking climate-related stakeholder expectations under Clause 4.2 (IP-02, IP-03), mitigated via A.7.11 (UPS/generator) and A.8.14 (dual-ISP SD-WAN/multi-AZ failover). Note: Amendment 1:2024 made zero changes to the 93 Annex A controls.

---

## 2. ISMS Scope Statement & Boundaries (Clause 4.3)
The ISMS governs the design, operation, and support of core digital financial/enterprise systems, member/customer PII processing, and underlying ICT infrastructure across:

### A. Organizational & Physical Boundaries
* **Head Office & Primary Data Room:** Nairobi Head Office (Server Room, NOC/SOC Operations, Executive & Back-Office Floors).
* **Regional Branch Network:** 4 Regional Branches connected via encrypted FortiGate SD-WAN / IPsec tunnels.
* **Authorized Remote Workforce:** Corporate-managed laptops connecting via MFA-enforced IKEv2 SAML/IPsec VPN.

### B. Logical Systems, Cloud Tenancy & External Interfaces
* **In-Scope Systems:** Core Banking/ERP Cluster (`AST-01`), Mobile & USSD API Gateway (`AST-02`), KYC & Biometric Vault (`AST-03`), Active Directory / Entra ID, FortiGate NGFWs, Wazuh SIEM, and AWS Production VPC (`eu-west-1` / `af-south-1`).
* **External Interfaces & Dependencies:** Safaricom/Telkom Fiber ISPs, Mobile Money & SMS Aggregators, ODPC Breach Portal, and CBK/SASRA regulatory reporting gateways.

### C. Annex A Exclusions & Justification (`Clause 6.1.3`)
* **Exclusions:** **None (0 of 93 controls excluded).** All 93 Annex A controls in [`data/soa.csv`](../data/soa.csv) are declared **Applicable (`Yes`)** to ensure full coverage across physical branches, hybrid cloud workloads, and internal/outsourced development interfaces.

---

## 3. Kenyan Statutory & Regulatory Register
* **Kenya Data Protection Act (KDPA, 2019) & ODPC Rules:** Lawful member PII/biometric processing, DPIA execution, and 72-hour breach reporting.
* **SASRA ICT Risk Management Guidelines:** Core banking access governance, business continuity testing, and board risk oversight.
* **Computer Misuse and Cybercrimes Act (CMCA, 2018):** Incident preservation and critical system protection.
