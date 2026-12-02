# Wildfire & Disaster Markets

## Current state (Dec 2026)
- Platforms have offered wildfire-related contracts historically and faced political scrutiny for “disaster betting.”
- Active markets are currently thinner than weather or earthquake ladders.
- Tornado monthly counts (Kalshi KXTORNADO) and volcano / hurricane season markets remain relevant.

## OSIRIS relevance
- `/api/fires` exposes NASA FIRMS hotspots in near-real time.
- Spatial clustering of high-confidence, high-FRP detections can serve as an early signal if/when fire-related markets appear.
- Combine with wind data and news for qualitative confirmation.

## Other disasters
- Volcano, tropical storm / hurricane counts, and landfall markets exist on Kalshi.
- Settlement sources: NHC, USGS, state fire agencies, etc. Always verify per market.

## Next steps
- Simple clustering script on `/api/fires` (DBSCAN or grid).
- Monitor for new fire or disaster market listings.
