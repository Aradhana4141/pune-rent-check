# Pune Rent Check

## Plan
| Phase | Scope | Done when |
|---|---|---|
| 1 (built) | True monthly cost, fair range, negotiation summary, rent submission | Tests pass |
| 2 | Collect 50+ real entries, moderation, rate limiting, deploy | Each target area has 5+ real entries |
| 3 | React frontend, commute search | Ranked localities for an office location |
| 4 | ML model | It beats the median on held-out data |

Not in v1: agreement uploads/OCR (privacy risk), livability scores (no verified source).

## Method
- True cost = rent + maintenance + parking + water + deposit x yearly rate / 12 + brokerage / 11.
- Fair range = middle 50% (25th to 75th percentile) of rents, excluding maintenance.
- Real entries are used once 5 match; until then demo rows. The two are never mixed.
- Under 5 matches for a furnishing type, all furnishing types are used.
- Entries are self-reported and unverified.

## Run
Needs Python 3.10+ and MongoDB (local or Atlas).

    cd backend
    pip install -r requirements.txt
    export MONGO_URL=mongodb://localhost:27017   # optional, this is the default
    python seed.py                               # fictional demo data
    uvicorn app:app --reload

Open http://localhost:8000. API docs are at /docs. Tests: `pytest`.

## Old listings for private testing
`python load_2021.py` (in `backend/`) replaces the demo rows with old listings (repo last updated December 2021, source unverified). Keep them off any public deployment. `python seed.py` switches back.
