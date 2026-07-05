# Security & Operational Practices

This document describes the security posture and operational practices for the FiveAsh Trial Router project. It prioritizes minimizing legal risk and avoiding storage or transmission of identifying health information (PHI) in the initial (non-HIPAA) phase.

Core principles
- Minimal PHI by default: collect only the minimum data needed for matching (age or age bracket, general location such as city or postal code, sex, and optional non-identifying biomarker flags). Avoid collecting names, full dates of birth, phone numbers, or government identifiers unless explicitly required and approved.
- Explicit consent: record consent timestamps for any profile creation or proxy entry. Consent records should be immutable and auditable.
- Manual contact flow: do not automatically transmit user-identifying information to trial sites. Contact requests must be reviewed and approved by a moderator or require explicit user opt-in that is logged and timestamped.
- Pseudonymize where possible: use user IDs or random GUIDs instead of names and emails when storing profile data that is not used for login or communication.
- Encryption & transport: TLS required for all web/API traffic. Sensitive fields should be encrypted at rest when stored in production.
- Access control & logging: enforce role-based access to production data; audit all accesses and admin actions. Keep logs of who accessed or exported data and when.
- Retention & deletion: default retention is 12 months for profiles and contact requests. Provide a delete endpoint and process to fully remove or anonymize data upon user request.
- Incident response: document steps for security incidents and breaches, including notification timelines and responsible contacts.

Operational practices (dev & prod)
- Development: use .env files and local Postgres; never check in production credentials. Use sample/test data only in development.
- Backups: only backup pseudonymized or non-identifying data for initial deployments. If backups include PHI in future, ensure encrypted backups and restricted access.
- Third-party services: require BAAs for any vendor that stores/receives identifying user data once you handle PHI. Until then, prefer vendors that allow pseudonymous workflows.

Contact & escalation
- Security & privacy contact (placeholder): security@fiveash-trial-router.example
- Legal contact (placeholder): legal@fiveash-trial-router.example

Notes
- This is an initial, conservative set of guidelines. If you later decide to handle PHI or support US-covered entities, perform a formal HIPAA readiness assessment and obtain legal counsel before proceeding.
