# Backlog: FiveAsh Trial Router

This file captures the prioritized backlog for the initial development of the trial-matching platform. Items are grouped into epics, and each user story includes acceptance criteria and suggested tasks.

Epic A — Foundation & Repo
- Story A.1: Project scaffolding and governance
  - Tasks:
    - Create repo structure, README.md, CONTRIBUTING.md, CODE_OF_CONDUCT.md, ISSUE_TEMPLATE.md
    - Create LICENSE (TBD; recommend MIT or similar permissive) and .gitignore
  - Acceptance:
    - Repo contains README.md and BACKLOG.md at root, contributing and license files

Epic B — Data ingestion (ClinicalTrials.gov)
- Story B.1: ETL: basic ClinicalTrials.gov ingestion for Alzheimer’s trials
  - Tasks:
    - Implement an ETL worker to call ClinicalTrials.gov study_fields API (or parse XML bulk) for conditions matching Alzheimer*/dementia keywords
    - Normalize core fields and write to Postgres trials and sites tables
    - Geocode site addresses and store lat/lon
    - Save raw inclusion/exclusion text for manual curation
  - Acceptance:
    - DB contains at least 100 Alzheimer’s-related trials with sites and geolocation
    - /trials endpoint returns normalized trials

- Story B.2: ETL tags and parsing
  - Tasks:
    - Extract simple tags from inclusion/exclusion text (amyloid PET, CSF, MMSE, APOE, lumbar puncture, biomarker)
    - Normalize age limits and gender fields
  - Acceptance:
    - Trials show tags for biomarker requirements when present; age fields are numeric ranges

Epic C — API & Search
- Story C.1: Trials search API
  - Tasks:
    - Implement /trials?query=&condition=&age=&lat=&lon=&radius=&phase=&status=
    - Support pagination and sorting (score, recency, distance)
  - Acceptance:
    - Search returns correct results for filters; tests cover filtering and pagination

- Story C.2: Trial detail API
  - Tasks:
    - Implement /trials/:nct to return full trial record, sites, and tags
  - Acceptance:
    - Trial detail endpoint returns expected fields with last_updated timestamp

Epic D — Rule-based matching & UX
- Story D.1: Rule-based matching engine
  - Tasks:
    - Define matching rules (age, sex, status, proximity, biomarker tags)
    - Implement scoring and explanation structure (which rule passed/failed)
    - Expose /matches endpoint that consumes a profile and returns scored trials with reasoning
  - Acceptance:
    - Matches include score and explanation; unit tests for rules exist

- Story D.2: Frontend match UI
  - Tasks:
    - UI for creating a profile (age, sex, location, optional biomarkers)
    - Display match reasons and highlight relevant inclusion/exclusion snippets
  - Acceptance:
    - A user can create a profile, run matching, and see explainable results

Epic E — Contact flows & admin
- Story E.1: Contact/referral form
  - Tasks:
    - Contact form on trial page that logs requests and optionally sends email to site contact
    - Rate-limiting and spam protection
  - Acceptance:
    - Contact requests are stored in DB and emails are sent (configurable)

- Story E.2: Admin dashboard
  - Tasks:
    - Admin UI to view contact requests, mark as addressed, and curate trial records
    - Ability to flag a trial as "caregiver-friendly" or "curation required"
  - Acceptance:
    - Admin can manage requests and curate trial metadata

Epic F — Accounts, caregivers, and consent
- Story F.1: Caregiver proxy accounts
  - Tasks:
    - Add caregiver account type and proxy profile creation with recorded consent (name, relation, timestamp)
    - Option for caregiver mode UI and printable/exportable trial packets
  - Acceptance:
    - Caregiver can create and manage a profile for a care recipient and provide recorded consent

- Story F.2: Auth & profiles
  - Tasks:
    - Implement passwordless email login or OAuth
    - Profile management endpoint for updating DOB/age, sex, location, biomarkers
  - Acceptance:
    - Users can sign in and update profiles; profile data is used by /matches

Epic G — Accessibility, content, legal & outreach
- Story G.1: Non-medical disclaimer & legal pages
  - Tasks:
    - Draft "Not medical advice" page and display banner on site
    - Draft privacy policy and data retention guidance
  - Acceptance:
    - Banner and pages exist in repo and text is reviewable

- Story G.2: Plain-language & caregiver resources
  - Tasks:
    - Create caregiver toolkit pages: checklists, visit prep, glossary
    - Create plain-language templates for trial summaries
  - Acceptance:
    - Resource pages are available and linked from trial pages

Epic H — Testing, monitoring & operations
- Story H.1: Testing
  - Tasks:
    - Unit tests for ETL, matching rules, and API endpoints
    - E2E tests for core flows (search -> detail -> contact)
  - Acceptance:
    - Tests run in CI (GitHub Actions) and cover critical paths

- Story H.2: Monitoring & alerts
  - Tasks:
    - Set up ETL scheduling with alerts on failures
    - Add analytics (searches, contact submissions, saved trials)
  - Acceptance:
    - Alerts trigger on ETL failure and analytics are available

Prioritization (first 6 weeks)
- Week 0: Sprint 0: repo + planning (README, backlog, choose stack)
- Week 1-2: Sprint 1: ETL, DB, /trials endpoints, basic search UI
- Week 3-4: Sprint 2: Matching engine, trial detail, contact form, basic admin
- Week 5-6: Sprint 3: Caregiver flows, auth, accessibility audit

TODOs (near-term, actionable)
1. Add CONTRIBUTING.md and issue templates (Sprint 0)
2. Implement ETL worker and DB schema (Sprint 1)
3. Create /trials API and basic search UI (Sprint 1)
4. Create rule-based matching endpoint and matching UI (Sprint 2)
5. Add caregiver proxy flow and consent recording (Sprint 3)
6. Draft legal pages and non-medical disclaimer (Sprint 0/1)

If you want, I can now:
- Convert the above backlog items into GitHub issues (one per task) and push them to the repo, or
- Scaffold the Next.js + TypeScript frontend + FastAPI backend skeleton and DB migrations.

Pick one: "Create GitHub issues from backlog" or "Scaffold Next.js + FastAPI" or tell me if you want changes to backlog structure.