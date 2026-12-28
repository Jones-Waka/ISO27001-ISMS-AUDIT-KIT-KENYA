# Business Impact Analysis (BIA) & Operational BC/DR Runbook (`A.5.29` / `A.5.30`)

**Document ID:** `DOC-12` | **Version:** `1.1` | **Standards:** ISO/IEC 27001:2022 (`A.5.29`, `A.5.30`, `A.8.13`, `A.8.14`), ISO 22301  
**Regulatory Alignment:** CBK Prudential Guidelines on Business Continuity, SASRA ICT Risk Management Guidelines, Data Protection Act, 2019 (DPA 2019)  
**Approved By:** CEO / Managing Director | **Effective Date:** `2026-12-28`

---

## 1. Critical System BIA & Recovery Objectives (RTO / RPO)

| System / Asset ID | Business Process | MTPD | Target RTO | Target RPO | Failover Architecture |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Core Banking / ERP (`AST-01`)** | Deposits, Loans, Clearing & Ledger Ops | 4 Hours | **2 Hours** | **15 Mins** | Synchronous DB replication + warm multi-AZ/DR standby |
| **Mobile & USSD API (`AST-02`)** | Digital Customer/Member Channels | 2 Hours | **1 Hour** | **5 Mins** | Multi-AZ cloud auto-scaling + dual-ISP BGP/SD-WAN |
| **KYC & Biometric Vault (`AST-03`)** | Onboarding & Physical Access Control | 24 Hours | **4 Hours** | **1 Hour** | Encrypted daily immutable snapshots + manual visitor register |

---

## 2. Crisis Activation Triggers & Escalation Call Tree
The **Head of ICT & InfoSec** (Crisis Coordinator) declares Disaster Recovery (DR) activation within **15 minutes** if any of the following triggers occur:
* **Unplanned Core Outage:** Core Banking/ERP (`AST-01`) or Mobile API (`AST-02`) unavailable for **> 30 minutes** with no immediate local restoration path.
* **Confirmed Cyber/Ransomware Event:** Active P1 ransomware or destructive malware alert confirmed in **Wazuh SIEM** requiring immediate production VLAN isolation.
* **Physical / Infrastructure Loss:** Severe power, fire, or primary fiber cut disabling the Head Office data room beyond UPS/generator autonomy.

### Crisis Call Tree & Roles
1. **Incident & Technical Failover Lead (`Head of ICT`):** Executes technical isolation, database promotion, and DNS/SD-WAN routing cutover.
2. **Executive Sponsor (`CEO / Managing Director`):** Authorizes full DR declaration, regulatory notifications (**CBK / SASRA**), and customer/member status advisories.
3. **Privacy & Legal Lead (`DPO`):** Evaluates potential personal data impact under **Section 43(1) of the Data Protection Act, 2019 (DPA 2019)**.

---

## 3. Step-by-Step Failover & Controlled Failback Runbook

### Phase A: Emergency Failover Execution
1. **Containment (`0–15 mins`):** If cyber-induced, isolate compromised Head Office VLANs on **FortiGate NGFWs** (`A.8.22`) and revoke active privileged sessions (`A.8.2`).
2. **Standby Promotion (`15–45 mins`):** Promote secondary database replica (`AST-01`) to primary read-write mode and verify immutable backup checkpoint integrity (`A.8.13`).
3. **Network & DNS Cutover (`45–75 mins`):** Shift branch SD-WAN IPsec tunnels and public API DNS records (`TTL 60s`) to the DR environment.
4. **Integrity & Smoke Testing (`75–105 mins`):** Verify ledger balance checksums, core API authentication, and Wazuh SIEM log ingestion before reopening customer/member traffic.

### Phase B: Controlled Failback (Post-Incident)
1. Schedule failback during an approved off-peak maintenance window (`CAB Ticket`, `A.8.32`) once primary infrastructure is certified clean and patched.
2. Enable reverse replication from DR to Primary, verify zero transaction delta, place system in brief read-only quiesce (< 10 mins), switch primary traffic back, and document the post-incident report (`A.5.27`).

---

## 4. Annual DR Failover Drill Record (`DR-2026-Q4`) & Continuity Sign-Off
* **Test Date & Scenario:** 14 November 2026 — Simulated primary fiber cut + core DB failover to secondary site.
* **Achieved Metrics:** Core DB (`AST-01`) recovered in **1h 22m** (within 2h RTO); data loss **< 4 mins** (within 15m RPO); Mobile API (`AST-02`) cut over in **28 mins** (within 1h RTO).
* **Post-Drill Action Closed:** Reduced public DNS TTL from `300s` to `60s` across all external endpoints.
* **Executive Continuity Sign-Off:** Verified by **Head of ICT** and **CEO / Managing Director** (`2026-12-28`).
