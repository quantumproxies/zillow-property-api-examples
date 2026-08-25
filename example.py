"""Minimal Zillow property details API call — one typed row per property.

Docs & schema: https://quanticdata.io/collectors/zillow-property-api/
"""
import json
import os

import requests

API = "https://api.quanticdata.io/v1/scraper/collectors/zillow_property/run"
KEY = os.environ["QD_API_KEY"]  # https://quanticdata.io/

payload = {
        "properties": [
            "29423772"
        ],
        "max_results": 1
    }

r = requests.post(
    API,
    headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"},
    json=payload,
    timeout=180,
)
r.raise_for_status()
data = r.json()["payload"]

for row in data["results"]:
    print(row.get("url"), row.get("address"), row.get("city"))
print(f"{len(data['results'])} propertys, cost ${data['cost']}")
