# Access Control & Privileged Identity Policy

**Document ID:** `ISMS-POL-02` | **ISO/IEC 27001:2022:** `A.5.15–A.5.18`, `A.8.2–A.8.5`

## 1. Core Access Guardrails
- **Least Privilege & Segregation of Duties:** Users receive only permissions required for their job role; maker-checker controls separate transaction initiation from approval.
- **Multi-Factor Authentication (MFA):** Phishing-resistant MFA is mandatory for all remote VPN access, cloud consoles, email, and privileged administrative sessions.
- **Privileged Access Management (PAM):** Shared emergency accounts are prohibited unless checked out through a logged PAM vault with individual attribution and session recording.

## 2. Joiner-Mover-Leaver (JML) & Attestation SLAs
- **Leaver Revocation:** Active Directory, SSO, cloud, and biometric access must be disabled within **15 minutes** of HR termination notification.
- **Quarterly Access Reviews:** System owners must attest to active user and DBA privilege lists every **90 days**.
