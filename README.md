# FiveAsh Trial Router

A platform to help people and caregivers discover and connect with clinical trials, starting with Alzheimer’s disease studies aggregated from ClinicalTrials.gov and other public registries.

IMPORTANT: We are an informational resource and platform — not medical professionals. This site does not provide medical advice, diagnosis, or treatment. Always consult a qualified healthcare professional before making decisions about clinical care or trial participation. See the `LEGAL_AND_PRIVACY` section below for wording to display on the site.

Goals
- Make Alzheimer’s-related clinical trials discoverable and understandable to laypeople and caregivers.
- Provide transparent, explainable matching (rule-based MVP) and clear contact/referral flows.
- Prioritize accessibility (WCAG AA), privacy-by-design, and trust (plain-language summaries, sourcing).

Core audiences
- People living with Alzheimer’s disease or cognitive impairment
- Caregivers and family members (proxy/consent workflows)
- Memory clinics, research centers, and advocacy groups

Recommended tech stack (MVP)
- Frontend: Next.js + TypeScript (SEO, SSR/SSG, accessibility)
- Backend: FastAPI (Python) for ETL and API, or Node (Fastify/Express) if the team prefers JS/TS
- Database: PostgreSQL with PostGIS for geo queries
- Background jobs: Celery (Python) or BullMQ (Node)
- Hosting: Vercel (frontend), Render/Railway/AWS/GCP (backend + DB). Choose HIPAA-ready infra only if required.
- Maps/geocoding: Mapbox or Google Maps; geocoding via Nominatim or Google Geocoding API
- Auth: Passwordless email links or Auth provider (Clerk/Auth0/NextAuth)

High-level architecture
- ETL worker fetches ClinicalTrials.gov study_fields or XML and writes normalized trial + site records to Postgres
- API exposes /trials (search), /trials/:nct, /matches, /contacts
- Frontend provides search UI, trial detail pages, profile-based matching, and contact forms
- Admin dashboard for curation, contact review, and marking caregiver-friendly trials

Privacy & legal
- Minimal PHI collection by default (age or DOB, sex, location, optional biomarkers). Require explicit consent for storing any clinical details.
- Prominent non-medical disclaimer banner and a dedicated “Not medical advice” page.
- If the platform will store or transmit identifiable health information and act on it (e.g., contacting clinics on behalf of a patient), consult legal counsel about HIPAA and consider a BAA with hosting.
- Data retention policy: configurable; purge/anonymize by default after a retention window unless user opts in.

Caregiver features (must-have)
- Proxy profile / caregiver account with recorded consent (who gave consent, relation, timestamp).
- Caregiver mode (simplified UI, read-aloud option, printable trial packets).
- Caregiver toolkit pages with checklists, questions to ask sites, and glossaries.

MVP scope (must-haves)
- Daily/weekly ingestion of Alzheimer’s-relevant trials from ClinicalTrials.gov
- Search with filters: condition, age, radius from zip/city, trial status, phase, biomarkers (tags)
- Trial details with plain-language summary, site map, and contact/referral form
- Simple profile (age, location, caregiver flag, optional biomarkers) and explainable rule-based matching
- Admin dashboard for curation and contact request management
- Accessibility baseline (WCAG AA) and plain-language content

Roadmap & sprints (high level)
- Sprint 0 (planning & repo): README, CONTRIBUTING, issue templates, choose stack and infra
- Sprint 1 (ETL & basic API): ClinicalTrials.gov ingestion, DB schema, /trials endpoints, simple search UI
- Sprint 2 (Matching & contact flows): rule-based matching, trial detail page explanations, contact form
- Sprint 3 (Accounts & admin): email login, proxy flows for caregivers, admin dashboard, accessibility audit
- Sprint 4 (Outreach & scale): SEO, resources, analytics, monitoring, ML ranking exploration

How you can contribute
- Create issues for features or bugs (we maintain a prioritized backlog in BACKLOG.md)
- Add README or docs improvements, plain-language rewrites for trial summaries, or translations
- Help with ETL parsers, acceptance criteria, and test cases (unit/integration/e2e)

Immediate next steps I can take
- Scaffold Next.js + TypeScript frontend and FastAPI backend (with DB schema & migration) if you want a code scaffold
- Create GitHub issues from the backlog (one issue per task) and assign/label them
- Draft the legal “Not medical advice” page and caregiver consent copy

Repository
https://github.com/p5245bzgyg-hue/fiveash-trial-router

Contact
If you want me to scaffold the initial project files (Next.js + FastAPI) or convert backlog items into GitHub issues, say so and I will create them.
