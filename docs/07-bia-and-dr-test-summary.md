# Business Impact Analysis (BIA) & DR Failover Test Summary (`A.5.29` / `A.5.30`)

**Document ID:** `ISMS-BIA-DR-01` | **Standards:** ISO/IEC 27001:2022 (`A.5.29`, `A.5.30`, `A.8.13`, `A.8.14`), ISO 22301

## 1. Critical System RTO / RPO Matrix

| System / Asset ID | Business Process | MTPD | Target RTO | Target RPO | Failover Mechanism |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Core Banking / ERP (`AST-01`)** | Deposits, Loans & Ledger Ops | 4 Hours | **2 Hours** | **15 Mins** | Synchronous DB replication + warm DR standby |
| **Mobile & USSD API (`AST-02`)** | Digital Member Channels | 2 Hours | **1 Hour** | **5 Mins** | Multi-AZ cloud auto-scaling + dual-ISP BGP |
| **KYC & Biometric Vault (`AST-03`)** | Onboarding & Physical Access | 24 Hours | **4 Hours** | **1 Hour** | Encrypted daily snapshots + manual fallback log |

## 2. Annual DR Failover Drill Record (`DR-2026-Q4`)
* **Test Date & Scope:** 14 November 2026 — Simulated primary fiber cut + core DB failover to secondary site.
* **Achieved Metrics:** Core DB recovered in **1h 22m** (within 2h RTO); data loss **< 4 mins** (within 15m RPO).
* **Lessons Learned:** Automated DNS TTL reduction from 300s to 60s to speed up branch SD-WAN cutover.
