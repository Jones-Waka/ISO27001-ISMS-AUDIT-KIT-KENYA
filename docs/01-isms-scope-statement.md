# Clause 4.3: Information Security Management System (ISMS) Scope Statement

**Document ID:** `DOC-01` | **Version:** `1.1` | **Approved By:** CEO / Managing Director | **Effective Date:** `2026-12-28`

---

## 1. Organizational & Physical Boundaries
The ISMS governs the design, operation, and support of core digital financial/enterprise systems, member/customer PII processing, and underlying ICT infrastructure across:
* **Head Office & Primary Data Room:** Nairobi Head Office (Server Room, NOC/SOC Operations, Executive & Back-Office Floors).
* **Regional Branch Network:** 4 Regional Branches connected via encrypted FortiGate SD-WAN / IPsec tunnels.
* **Authorized Remote Workforce:** Corporate-managed laptops connecting via MFA-enforced IKEv2 SAML/IPsec VPN.

## 2. Logical Systems, Cloud Tenancy & Interfaces
* **In-Scope Systems:** Core Banking/ERP Cluster (`AST-01`), Mobile & USSD API Gateway (`AST-02`), KYC & Biometric Vault (`AST-03`), Active Directory / Entra ID, FortiGate NGFWs, Wazuh SIEM, and AWS Production VPC (`eu-west-1` / `af-south-1`).
* **External Interfaces & Dependencies:** Safaricom/Telkom Fiber ISPs, Mobile Money & SMS Aggregators, ODPC Breach Portal, and CBK/SASRA regulatory reporting gateways.

## 3. Annex A Exclusions & Justification (`Clause 6.1.3`)
* **Exclusions:** **None (0 of 93 controls excluded).** All 93 Annex A controls in `data/soa.csv` are declared **Applicable (`Yes`)** to ensure comprehensive coverage across physical branches, hybrid cloud workloads, and internal/outsourced development interfaces.
