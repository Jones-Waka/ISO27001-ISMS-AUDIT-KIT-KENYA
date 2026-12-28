# Operational Security Procedures Runbook (Annex A Technical SOPs)

**Document ID:** `DOC-07` | **Version:** `1.1` | **Standards:** ISO/IEC 27001:2022 (`A.8.8`, `A.8.13`, `A.8.24`, `A.8.25`, `A.8.32`)

---

## 1. Technical Vulnerability & Patch Management Procedure (`A.8.8`)
* **Discovery:** Automated authenticated vulnerability scans execute monthly across all servers, endpoints, firewalls, and cloud workloads; external perimeter scans run weekly.
* **Remediation SLAs:**
  * **Critical (`CVSS 9.0–10.0`):** Patch or deploy compensating WAF/IPS virtual patch within **< 72 hours**.
  * **High (`CVSS 7.0–8.9`):** Remediate within **14 calendar days**.
  * **Medium (`CVSS 4.0–6.9`):** Remediate within **45 calendar days** or record formal risk acceptance (`Clause 6.1.3 f`).

## 2. Cryptographic Key Management Lifecycle (`A.8.24`)
* **Algorithms & Protocols:** Enforce **TLS 1.3** (minimum TLS 1.2) for all external APIs/VPNs and **AES-256** (via AWS KMS Customer Managed Keys or HSM) for databases, backups, and PII fields.
* **Key Generation & Rotation:** Cryptographic keys are generated inside KMS/HSM with strict separation of duties (key custodians cannot access plaintext PII). Automated annual key rotation is enforced; compromised keys are revoked and rotated within **< 4 hours**.

## 3. Secure Change Management & SDLC Release Procedure (`A.8.25`, `A.8.32`)
* **Environment Isolation (`A.8.31`):** Developers have zero direct write access to Production; UAT environments must use masked/synthetic datasets (`A.8.33`).
* **Pre-Release Gates:** Every production deployment requires: (1) peer code review + SAST/dependency scan, (2) documented backout/rollback plan, and (3) formal Change Advisory Board (CAB) approval ticket prior to the maintenance window.

## 4. Backup Verification & Disaster Recovery Failover Procedure (`A.8.13`, `A.5.30`)
* **3-2-1 Immutable Backup Rule:** Daily encrypted snapshots replicated off-site to object-locked immutable storage (`30-day` daily, `12-month` monthly, `7-year` statutory archive).
* **Restore & Failover Testing:** Automated sandbox restore verification runs monthly; full multi-site DR failover drills execute annually against documented RTO (**2 hours**) and RPO (**15 minutes**) targets.
