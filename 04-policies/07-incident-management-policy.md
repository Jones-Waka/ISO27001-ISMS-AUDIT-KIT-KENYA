# Information Security Incident Management Policy

**Document ID:** `DOC-10` | **Clause / Controls:** `A.5.24`, `A.5.25`, `A.5.26`, `A.5.27`, `A.5.28`  
**Version:** `1.0` | **Owner:** InfoSec Lead | **Approved By:** CEO / Managing Director | **Effective Date:** `2026-12-28`

---

## 1. Purpose & Lifecycle Scope (`A.5.24`)
This policy establishes the end-to-end governance lifecycle for detecting, triaging, containing, eradicating, recovering from, and learning from information security events and incidents across all in-scope systems, regional branches, and cloud workloads. Statutory breach notifications are executed under **`DOC-04` (`03-incident-response-odpc-sop.md`)**.

## 2. Detection, Triage & Severity Classification (`A.5.25`)
* **Event Ingestion:** All firewalls, servers, endpoints, and cloud logs forward to centralized SIEM (`Wazuh`), with staff reporting channels (`A.6.8`) monitored 24/7.
* **Severity Tiers & Response SLAs:**
  * **P1 — Critical:** Active ransomware, core banking/ERP outage, or confirmed PII exfiltration (**Triage < 30 mins; Containment < 2 hours**).
  * **P2 — High:** Confirmed malware on isolated host, brute-force escalation attempt, or single-branch link loss (**Triage < 1 hour; Containment < 4 hours**).
  * **P3 — Medium:** Policy violation, blocked phishing payload, or non-critical vulnerability alert (**Triage < 4 hours**).
  * **P4 — Low:** Informational anomaly or false positive (**Triage < 24 hours**).

## 3. Containment, Eradication, Recovery & Forensics (`A.5.26`, `A.5.28`)
* **Containment & Eradication:** Incident Lead isolates affected VLANs/endpoints, revokes compromised credentials, and removes malicious artifacts prior to restoring services from verified clean backups (`A.8.13`).
* **Forensic Chain of Custody (`A.5.28`):** Volatile memory, disk images, and immutable SIEM logs are hashed (`SHA-256`) and preserved under documented chain-of-custody logs aligned with the **Kenya Computer Misuse and Cybercrimes Act (CMCA, 2018)**.

## 4. Post-Incident Review (`A.5.27`)
* Every P1 and P2 incident requires a formal **Root-Cause Post-Mortem** within **5 business days**, feeding lessons learned into `data/risks.csv`, SIEM correlation rules, and `05-internal-audit/03-capa-tracker.csv`.
