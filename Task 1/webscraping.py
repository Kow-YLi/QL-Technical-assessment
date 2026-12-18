import csv
import time
from unittest import result
from unittest import result
import requests
import pandas as pd

API_URLS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://overpass.private.coffee/api/interpreter",
    "https://maps.mail.ru/osm/tools/overpass/api/interpreter",
]
OUTPUT_FILE = "store.csv"
COLUMNS = ["Brand", "Store Name", "Latitude", "Longitude", "Address"]

BRANDS = {"99 Speedmart": "^99 ?Speed ?mart", "7-Eleven": "^(7|seven)[ -]?(eleven|11)", "CU": "^CU($| )"}

def call_api(pattern):
    query = f"""
    [out:json][timeout:180];
    area["ISO3166-1"="MY"]
    [admin_level=2]->.searchArea;
    (
      nwr["shop"]["brand"~"{pattern}",i](area.searchArea);
      nwr["shop"]["name"~"{pattern}",i](area.searchArea);
    );
    out center tags;
    """

    for url in API_URLS * 2:  # Try each URL twice
        try:
            r = requests.post(url, data={"data": query}, timeout=200, headers={"User-Agent": "internship-webscraper/1.0"})
            r.raise_for_status()
            result = r.json()
            if "error" in result.get("remark", ""):
                raise ValueError(f"Overpass API error: {result['remark']}")
            return result["elements"]
        except (requests.RequestException, ValueError) as e:
            print(f"Retrying : {e}")
            time.sleep(30)  # Wait before retrying
    
    raise SystemExit("All servers failed. Try again later.")


rows = []
for brand, pattern in BRANDS.items():
    for store in call_api(pattern):
        tags = store.get("tags", {})
        place = store.get("center", store)
        address = [tags.get("addr:" + k) for k in ("full", "housenumber", "street", "city", "postcode", "state")]
        rows.append({
            "Brand": brand,
            "Store Name": tags.get("name", brand),
            "Latitude": place.get("lat"),
            "Longitude": place.get("lon"),
            "Address": ", ".join(a for a in address if a),
        })
    print(brand, "done. Total so far:", len(rows))

pd.DataFrame(rows).to_csv("store.csv", index=False, encoding="utf-8-sig")
print("Saved store.csv")
