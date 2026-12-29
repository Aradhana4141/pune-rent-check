import os, statistics
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal

from fastapi import Depends, FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from pymongo import MongoClient

Locality = Literal["Hinjewadi", "Wakad", "Kharadi", "Baner", "Wagholi", "Hadapsar"]
Furnishing = Literal["unfurnished", "semi", "full"]
MIN_ROWS = 5

client = MongoClient(os.getenv("MONGO_URL", "mongodb://localhost:27017"), serverSelectionTimeoutMS=3000)

def get_entries():
    return client.punerent.entries

class Entry(BaseModel):
    locality: Locality
    bhk: int = Field(ge=1, le=3)
    furnishing: Furnishing
    rent: int = Field(ge=3000, le=300000)

class Quote(Entry):
    maintenance: int = Field(0, ge=0, le=50000)
    parking: int = Field(0, ge=0, le=20000)
    water: int = Field(0, ge=0, le=20000)
    deposit: int = Field(0, ge=0, le=3000000)
    brokerage: int = Field(0, ge=0, le=300000)
    rate: float = Field(7, ge=0, le=20)

def true_cost(q: Quote):
    parts = {"Rent": q.rent, "Maintenance": q.maintenance, "Parking": q.parking, "Water": q.water,
             "Interest lost on deposit": round(q.deposit * q.rate / 1200),
             "Brokerage, spread over 11 months": round(q.brokerage / 11)}
    return {"parts": parts, "total": sum(parts.values())}

def fair_range(col, q: Quote):
    base = {"locality": q.locality, "bhk": q.bhk}
    for demo in (False, True):
        for extra in ({"furnishing": q.furnishing}, {}):
            rents = [d["rent"] for d in col.find({**base, **extra, "demo": demo})]
            if len(rents) >= MIN_ROWS:
                low, mid, high = (round(x) for x in statistics.quantiles(rents, n=4, method="inclusive"))
                n = len(rents)
                return {"low": low, "median": mid, "high": high, "count": n, "demo": demo,
                        "all_furnishing": not extra,
                        "confidence": "high" if n >= 30 else "medium" if n >= 15 else "low",
                        "verdict": "below" if q.rent < low else "above" if q.rent > high else "within",
                        "diff_percent": round((q.rent - mid) / mid * 100, 1)}
    return None

app = FastAPI(title="Pune Rent Check")

@app.post("/api/check")
def check(q: Quote, col=Depends(get_entries)):
    return {"cost": true_cost(q), "market": fair_range(col, q)}

@app.post("/api/entries", status_code=201)
def add_entry(e: Entry, col=Depends(get_entries)):
    col.insert_one({**e.model_dump(), "demo": False, "created": datetime.now(timezone.utc)})
    return {"saved": True}

app.mount("/", StaticFiles(directory=Path(__file__).parent.parent / "frontend", html=True))
