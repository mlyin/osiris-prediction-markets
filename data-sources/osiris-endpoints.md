# OSIRIS Public Endpoints (osirisai.live)

All endpoints are unauthenticated GETs returning JSON.

## /api/stats
Aggregate counters.
```json
{
  "stats": {
    "flights": 5699,
    "sats": 18589,
    "cctv": 67248,
    "weather": 11,
    "nuclear": 64,
    "incidents": 151
  },
  "timestamp": "2026-12-02T00:44:03.597Z"
}
```

## /api/earthquakes
USGS-derived. Array under `"earthquakes"`.
Key fields: `id`, `lat`, `lng`, `depth`, `magnitude`, `place`, `time` (ms), `url`, `tsunami`.

## /api/fires
NASA FIRMS hotspots. Array under `"fires"`.
Fields: `lat`, `lng`, `brightness`, `confidence`, `date`, `frp`, `type`.

## /api/conflicts
Fixed conflict zones with severity and recent headlines.
Examples: ukraine, gaza, lebanon, sudan, myanmar.

## /api/maritime
Static major ports (Shanghai, Singapore, etc.). Currently shows `LIVE: 0` — limited live AIS.

## /api/flights
ADS-B aggregated commercial / private / military / jets + GPS jamming zones.

## Others
- `/api/gdelt` — geocoded events
- `/api/satellites`
- `/api/weather` (severe events)
- Full list on https://osirisai.live/docs

## Notes
- Rate limits exist; poll reasonably.
- Data is normalized from public upstream sources (USGS, NASA FIRMS, ADS-B, etc.).
- Maritime and some conflict data is partly static.
