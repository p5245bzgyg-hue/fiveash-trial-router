"""ETL proof-of-concept: fetch Alzheimer-related trials from ClinicalTrials.gov study_fields API

This script is a minimal example for local inspection. It is not production ready.
"""
import requests
import json

BASE = "https://clinicaltrials.gov/api/query/study_fields"

# Simple keyword list for Alzheimer-related studies
CONDITION_KEYWORDS = ["Alzheimer", "Alzheimer's", "dementia", "cognitive impairment"]

FIELDS = [
    "NCTId", "BriefTitle", "Condition", "BriefSummary", "OverallStatus",
    "MinimumAge", "MaximumAge", "Gender", "LocationFacility", "LocationCity",
    "LocationState", "LocationCountry", "LocationZipPostalCode", "LastUpdatePostDate"
]

OUTPUT = "data/samples/ctgov_alz_samples.json"

params = {
    "expr": "Alzheimer OR dementia",
    "fields": ",".join(FIELDS),
    "min_rnk": 1,
    "max_rnk": 100,
    "fmt": "JSON"
}

resp = requests.get(BASE, params=params, timeout=30)
resp.raise_for_status()
data = resp.json()

studies = data.get("StudyFieldsResponse", {}).get("StudyFields", [])

normalized = []
for s in studies:
    normalized.append({
        "nct_id": s.get("NCTId", [None])[0],
        "title": s.get("BriefTitle", [None])[0],
        "conditions": s.get("Condition", []),
        "brief_summary": s.get("BriefSummary", [None])[0],
        "status": s.get("OverallStatus", [None])[0],
        "min_age": s.get("MinimumAge", [None])[0],
        "max_age": s.get("MaximumAge", [None])[0],
        "gender": s.get("Gender", [None])[0],
        "locations": [],
        "last_updated": s.get("LastUpdatePostDate", [None])[0]
    })

# Save sample output
with open(OUTPUT, "w", encoding="utf-8") as f:
    json.dump(normalized, f, ensure_ascii=False, indent=2)

print(f"Wrote {len(normalized)} sample records to {OUTPUT}")
