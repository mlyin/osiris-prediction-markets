# Earthquake Markets Research

## Platforms
- **Kalshi**: “Biggest earthquake today” live ladders, longer-dated magnitude markets (CA 8.0 before 2027 ~3%, Japan 8.0 before 2030 ~32%), monthly tornado counts (related disaster category).
- **Polymarket**: Global M6.5+ / 7.0+ ladders by date, weekly count brackets, location markets. High volume on some year-end magnitude thresholds.

## Resolution
Almost always USGS Earthquake Hazards Program (preferred magnitude, ComCat).
- Preferred magnitude is usually locked after a short revision window (often 24h or end of third calendar day).
- Markets include extension periods if an event is recorded but magnitude not finalized.
- Non-earthquake events (blasts, etc.) are excluded.

## OSIRIS relevance
- `/api/earthquakes` is a clean, normalized USGS feed.
- Useful for real-time anomaly alerts (M5.5+ or unusual clusters) that can be cross-checked against open “biggest today” or weekly count markets.
- Low latency relative to some public dashboards.

## Strategy sketch
1. Poll `/api/earthquakes` every 30–60s.
2. Filter magnitude >= 5.5 (or configurable).
3. Alert with place, magnitude, depth, USGS URL.
4. Manually or via API check relevant Kalshi/Polymarket books for mispricing.

## Notes
- Global M6.5+ in a given week is relatively common; markets price this in.
- Big edge is speed on “biggest today” or unexpected clusters, not long-dated magnitude forecasts.
