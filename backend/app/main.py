from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="FiveAsh Trial Router API (dev)")

class Profile(BaseModel):
    age: Optional[int]
    sex: Optional[str]
    location: Optional[str]
    biomarkers: Optional[List[str]] = []

@app.get("/trials")
async def list_trials(query: Optional[str] = None, page: int = 1):
    # Placeholder: integrate with DB
    return {"trials": [], "page": page, "query": query}

@app.get("/trials/{nct}")
async def get_trial(nct: str):
    # Placeholder: fetch trial by NCT ID
    return {"nct_id": nct, "title": "(placeholder)"}

@app.post("/matches")
async def matches(profile: Profile):
    # Placeholder: call matching engine
    return {"matches": [], "profile": profile.dict()}
