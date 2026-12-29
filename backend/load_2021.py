"""Private testing only: old listings, unverified source, no licence seen. Don't publish or commit the data.
Replaces the demo rows. Run seed.py to switch back."""
import csv, io, urllib.request
from app import get_entries

URL = "https://raw.githubusercontent.com/Prashanttiwari0412/House-Rent-Prices-prediction-of-Metropolitan-Cities-in-India/21dcafcf28fd88aa3d96eb058036b0936495b514/Pune_rent.csv"
AREAS = {"Hinjewadi", "Wakad", "Kharadi", "Baner", "Wagholi", "Hadapsar"}
FURNISH = {"Unfurnished": "unfurnished", "Semi-Furnished": "semi", "Furnished": "full"}

def rows(text):
    unique = {tuple(r.items()): r for r in csv.DictReader(io.StringIO(text))}
    for r in unique.values():
        if r["layout_type"] == "BHK" and r["locality"] in AREAS and int(float(r["bedroom"])) in (1, 2, 3):
            yield {"locality": r["locality"], "bhk": int(float(r["bedroom"])), "demo": True,
                   "furnishing": FURNISH[r["furnish_type"]], "rent": int(float(r["price"].replace(",", "")))}

if __name__ == "__main__":
    data = list(rows(urllib.request.urlopen(URL, timeout=30).read().decode("utf-8-sig")))
    assert data, "No rows found"
    col = get_entries()
    col.delete_many({"demo": True})
    col.insert_many(data)
    print(len(data), "reference rows loaded")
