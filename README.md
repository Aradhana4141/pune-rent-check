# Pune Rent Check (v1)

Shows the true monthly cost of a rented flat and compares the rent with similar flats.

## Features
- True cost: rent, maintenance, parking, water, deposit interest, brokerage
- Typical rent range and median
- Negotiation note
- Rent submission

Seed data is made up for demonstration, not market data.

## Stack
FastAPI, MongoDB, HTML, CSS, JavaScript

## Run (needs MongoDB)
    cd backend
    python -m pip install -r requirements.txt
    python seed.py
    python -m uvicorn app:app --reload

## Roadmap
- v2: real data, moderation, React frontend, deployment
- v3: commute search, more filters, ML if it beats the median