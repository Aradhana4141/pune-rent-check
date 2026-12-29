"""Fictional demo rows so the app works on day one. Not market data."""
import random
from app import get_entries

col = get_entries()
col.create_index([("locality", 1), ("bhk", 1), ("demo", 1), ("furnishing", 1)])
col.delete_many({"demo": True})
random.seed(1)
areas = {"Hinjewadi": 22000, "Wakad": 24000, "Kharadi": 28000, "Baner": 30000, "Wagholi": 17000, "Hadapsar": 23000}
col.insert_many([
    {"locality": a, "bhk": b, "furnishing": f, "demo": True,
     "rent": round(base * {1: .7, 2: 1, 3: 1.4}[b] * m * random.uniform(.85, 1.15), -2)}
    for a, base in areas.items() for b in (1, 2, 3)
    for f, m in (("unfurnished", .9), ("semi", 1), ("full", 1.18)) for _ in range(8)])
print("Demo data loaded")
