import mongomock
from fastapi.testclient import TestClient
from app import app, get_entries

col = mongomock.MongoClient().db.entries
app.dependency_overrides[get_entries] = lambda: col
api = TestClient(app)
flat = {"locality": "Wakad", "bhk": 2, "furnishing": "semi", "rent": 22000}

def test_flow():
    r = api.post("/api/check", json={**flat, "maintenance": 3000, "deposit": 66000, "brokerage": 22000}).json()
    assert r["cost"]["total"] == 27385 and r["market"] is None
    for rent in (20000, 21000, 22000, 23000, 24000):
        assert api.post("/api/entries", json={**flat, "rent": rent}).status_code == 201
    m = api.post("/api/check", json={**flat, "rent": 26000}).json()["market"]
    assert (m["low"], m["median"], m["high"], m["verdict"], m["demo"]) == (21000, 22000, 23000, "above", False)
    assert api.post("/api/entries", json={**flat, "rent": 5}).status_code == 422
    assert api.get("/").status_code == 200
