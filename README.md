# OSIRIS + Prediction Markets Research

Research repo for using real-time OSINT data from [OSIRIS](https://osirisai.live) (and its public `/api/*` endpoints) to inform trading on Kalshi and Polymarket weather, earthquake, disaster, and geopolitics markets.

## Goals
- Map OSIRIS live feeds (earthquakes, fires, flights, conflicts, weather) to specific Kalshi / Polymarket contracts.
- Identify model-vs-market edges, speed advantages, and anomaly signals.
- Build lightweight pollers and alert prototypes.
- Iterate research notes over time.

## Current high-priority tracks (Dec 2026)
1. **Weather** — Kalshi daily high/low + rain markets. Settlement usually NWS CLI / The Weather Company for named stations (Central Park for NYC, Midway for Chicago, Hobby for Houston, etc.).
2. **Earthquakes** — USGS-backed magnitude ladders and “biggest today” markets on both platforms.
3. **Wildfires** — NASA FIRMS via OSIRIS `/api/fires` for early detection when markets exist.
4. **Geopolitics / chokepoints** — Conflict zones + military flights + news for Hormuz, Ukraine, Iran-related markets.
5. **Automation** — Simple Python pollers that can later push alerts.

## Quick start
```bash
python scripts/poll_osiris.py
```

## Data sources
See `data-sources/` for endpoint schemas and settlement rules.

## Status
Initial research notes written 2026-12-01. Repository created and structure pushed.
