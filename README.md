# Zillow property details API — examples

Full detail per zpid — price, beds/baths, size, year, description, price history, photos.

**Live page, full schema & pricing → [quanticdata.io/collectors/zillow-property-api/](https://quanticdata.io/collectors/zillow-property-api/)**

One row per property from the Zillow home-details page: address, listing status, home type, price with currency, beds/baths, living area, lot size, year built, coordinates, description, last-sold data, the recent price history, brokerage/MLS attribution and photo URLs. Zestimate/rent-Zestimate are included only when Zillow server-renders them for that page — they are null otherwise, not guessed. Pair with zillow_search to discover zpids.

## Quick start (curl)

```bash
curl -X POST https://api.quanticdata.io/v1/scraper/collectors/zillow_property/run \
  -H "Authorization: Bearer $QD_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"properties": ["29423772"], "max_results": 1}'
```

## Python

See [`example.py`](example.py):

```bash
export QD_API_KEY=qd_live_...   # https://quanticdata.io/
python3 example.py
```

## Inputs

- `properties` (array, required) — zpids or /homedetails/ URLs (zillow_search returns both).
- `max_results` (integer) — How many properties to deliver at most (1–20). You pay only for delivered properties.

## Output — one row per property

| field | type | description |
|---|---|---|
| `zpid` | string | Zillow property id. |
| `url` | string | Home-details URL. |
| `address` | string | Street address. |
| `city` | string | City. |
| `state` | string | State. |
| `zipcode` | string | ZIP. |
| `status` | string | Listing status (FOR_SALE, SOLD…). |
| `home_type` | string | SINGLE_FAMILY, CONDO… |
| `price` | number | Listing price. |
| `currency` | string | Price currency. |
| `zestimate` | number | Zestimate when server-rendered. |
| `rent_zestimate` | number | Rent Zestimate when server-rendered. |
…and 17 more fields — full schema on the [live page](https://quanticdata.io/collectors/zillow-property-api/).

## Pricing

**$0.003 per delivered property** ($3 per 1,000). A run that delivers nothing costs nothing, and failed rows are never billed. The $2/month free allowance covers roughly 666 propertys — no card required.

## Links

- This collector: https://quanticdata.io/collectors/zillow-property-api/
- All collectors: https://quanticdata.io/collectors/
- Docs: https://quanticdata.io/docs/
