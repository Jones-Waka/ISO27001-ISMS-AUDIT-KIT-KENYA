# Acceptable Use & Generative AI Governance Policy

**Document ID:** `ISMS-POL-04` | **ISO/IEC 27001:2022:** `A.5.10`, `A.8.23` | **Alignment:** ISO/IEC 42001 & KDPA

## 1. Corporate Asset & Network Usage
- Corporate endpoints, email, and network links are monitored via EDR, NGFW web filtering, and SIEM logging to prevent malware, data exfiltration, and shadow IT.
- Unapproved USB storage media, unauthorized remote-access tools, and unencrypted personal file-sharing services are blocked on corporate VLANs.

## 2. Generative AI Data Classification Boundaries
- **Strictly Prohibited in Public AI:** Customer/member PII, national IDs, biometric logs, financial ledgers, credentials, and firewall/cloud configs must **never** be entered into public LLM tools.
- **Enterprise AI Tenants Only:** Internal SOPs and anonymized drafts may only be processed in CAB-approved enterprise AI workspaces with zero-data-retention guarantees.
- **Human Verification:** Staff remain accountable for reviewing all AI-assisted code, configurations, and client communications before deployment.
