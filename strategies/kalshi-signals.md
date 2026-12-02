# Testable Kalshi Signals — Dec 2026

Concrete signals derived from OSIRIS + public data that can be paper-traded or live-tested on Kalshi. Ranked by near-term testability.

## 1. Earthquake “Biggest Today” Speed Signal (Highest Priority)
**Market**: Kalshi `KXBIGGESTQUAKE` series (e.g. “What will the biggest earthquake be today?” with magnitude ladders).

**Signal**:
- Poll OSIRIS `/api/earthquakes` (or direct USGS) every 30–60 seconds.
- When a new event with magnitude ≥ 5.0 appears (or the running max for the UTC day increases), alert immediately.
- Compare the new magnitude against the live order book on the corresponding ladder rungs (e.g. “at least 5.2”, “at least 5.4”, “at least 5.6”, “at least 6.0”, “at least 7.0”).
- If the market has not yet repriced the higher rungs to near-certainty, take the underpriced Yes side.

**Why it can work**:
- Settlement is clean USGS preferred magnitude (usually finalized within hours).
- Markets are relatively thin; a fresh M5.5+ can reprice multiple rungs.
- OSIRIS normalizes the feed and is low-latency relative to many dashboards.

**Test plan**:
1. Log every M≥5.0 event with timestamp.
2. Snapshot Kalshi book (yes_bid / yes_ask) for the relevant day series 30s, 2min, and 10min after the event.
3. Measure how often the higher rungs lag.
4. Paper-trade the first 20 events.

**Current observation (2026-12-01)**: Recent max is M5.0 south of Fiji. Markets for “biggest today” are actively traded.

## 2. Weather Daily High / Low Model-vs-Market Divergence
**Markets**: Kalshi daily high/low series (`KXHIGHNY`, `KXHIGHCHI`, `KXHIGHMIA`, etc.) across ~24 US cities.

**Signal**:
- Pull the ensemble mean / NBM / HRRR point forecast for the exact settlement station (Central Park KNYC for NYC, Midway KMDW for Chicago, Hobby KHOU for Houston, etc.).
- Compare the forecast probability of each 2°F bracket against the live Kalshi implied probability.
- Flag when |model_prob − market_prob| > 8–10 percentage points and the market is still liquid.

**Why it can work**:
- Settlement is deterministic (NWS CLI or The Weather Company for the named station).
- Station mismatch is a known source of error; trading the correct station creates an edge.
- Late-day running high/low vs. final CLI can create additional intraday opportunities.

**Test plan**:
1. Build a station-to-series mapping table.
2. Daily at 06:00 and 12:00 local, score all open brackets for 5–8 liquid cities.
3. Paper-trade the largest positive edges for 2 weeks and track realized vs. forecast accuracy.

**Supporting data**:
- Public Kalshi API: `GET https://external-api.kalshi.com/trade-api/v2/markets?series_ticker=KXHIGHNY&status=open`
- NWS / Open-Meteo / model APIs for station forecasts.
- OSIRIS weather layers for qualitative confirmation only.

## 3. Rain “Will It Rain Today” Probability Edge
**Markets**: Kalshi daily rain markets (“Will it rain in [city] on [date]?”). Settlement = measurable precip ≥ 0.01" at the station of record.

**Signal**:
- Use NWS PoP or ensemble probability of measurable precip for the settlement station.
- Historical analysis shows NWS PoP is often slightly conservative; markets sometimes overprice Yes.
- Flag when market Yes > model PoP + 8–12 points on low-volume days.

**Test plan**:
- Log 30 days of Miami, Tampa, Seattle, NYC rain markets vs. NWS PoP.
- Track hit rate of the “fade overpriced Yes” side.

## 4. Tornado Monthly Count (Secondary)
**Market**: Kalshi `KXTORNADO` (number of tornadoes this month).

**Signal**:
- Monitor SPC convective outlooks and OSIRIS severe weather / news layers for multi-day high-risk periods.
- When a major outbreak is forecast but the market has not fully priced the higher count brackets, lean Yes on the elevated thresholds.
- Reverse after the outbreak passes and counts are known.

**Caveat**: Volume is thinner than temperature markets; treat as a qualitative overlay.

## 5. Wildfire / Disaster (Watch Only for Now)
**Status**: Active wildfire markets are currently thin. NASA FIRMS via OSIRIS `/api/fires` (hundreds of hotspots) is useful for early detection research, but not yet a primary Kalshi trading signal.

**Action**: Keep a simple clustering script ready. Revisit if Kalshi lists new fire or acreage markets.

## 6. Geopolitics (Qualitative Speed Only)
**Markets**: Mostly Polymarket (Hormuz traffic, ceasefires). Kalshi has limited pure geopolitics weather-adjacent markets.

**Signal**: OSIRIS `/api/conflicts` + military flight density + headline velocity can give 1–5 minute awareness edges. Not a pure quantitative Kalshi signal today.

## Recommended Next Implementation
1. Enhance `scripts/poll_osiris.py` into an earthquake alert that also queries the Kalshi public markets API for the current `KXBIGGESTQUAKE` series.
2. Create a weather station mapping + daily scorer script.
3. Log results in `notes/` for iterative review.

All signals above are designed to be paper-traded first with clear logging so we can measure actual edge before risking capital.
