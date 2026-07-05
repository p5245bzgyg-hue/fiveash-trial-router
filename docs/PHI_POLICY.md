# PHI and Contact Flow Policy (Draft)

Purpose
This policy documents how the platform will handle personally identifying information and how contact requests to trial sites are processed to minimize legal risk.

Default behavior (non-HIPAA mode)
- Profiles: stored with minimal information only (age or age range, sex, city/postal code, optional biomarker flags). No names, no phone numbers, no full DOB are stored by default.
- Contact requests: when a user requests that a site contact them about a trial, the platform does NOT automatically forward identifying contact details to the site. Instead, the platform:
  1. Records the contact request in the database with a pseudonymous user ID and the trial/site requested.
  2. Sends a moderator notification to review the request.
  3. The moderator may (a) send an email template to the site with the user's message and request that the site respond via an opt-in channel, or (b) assist the user in arranging contact without sharing identifying info until explicit consent is recorded.
- Explicit opt-in: if a user chooses to share identifying contact details with a site, the user must explicitly opt in on the contact form and confirm with a checkbox. The platform will record the opt-in and timestamp. This feature will be disabled by default until legal review is completed.

Caregiver/proxy flows
- Proxy creation requires recording the caregiver's name and relation and an explicit consent statement confirming permission to act on behalf of the care recipient. This consent is stored as an immutable record but the profile for the care recipient should follow the minimal-PHI defaults unless explicit identity fields are provided.

Retention
- Default retention: 12 months for profiles and contact requests. After retention period expires, data will be anonymized or deleted, per user settings.

Export
- Exports of contact or profile data are blocked by default. Admins will require explicit justification and an audit trail for any export. Production exports that include identifying info require legal approval and a BAA with the hosting vendor.

Auditing
- All actions that read, modify, or export user profile or contact data are logged with user id, actor id, action, and timestamp.

Review
- This policy is a draft and must be reviewed by project maintainers and legal counsel before enabling features that transmit PHI.
