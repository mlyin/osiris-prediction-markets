# Weather Markets Research

## Kalshi
- Dominant venue for daily high/low temperature brackets and rain markets across ~24 US cities.
- Settlement primarily on NWS Climatological Report (CLI) or The Weather Company for a **named station** (not always the main airport).
  - NYC: CLINYC / KNYC (Central Park)
  - Chicago: KMDW (Midway, not O’Hare)
  - Houston: KHOU (Hobby)
  - LA: often KCQT or KLAX depending on series
- On-request RFQ weather markets (precip_hours in production for contiguous US).
- Live weather index available via Kalshi API for some cities.

## Polymarket
- Weather markets exist but generally thinner than Kalshi.
- Resolution sources vary; always check market rules.

## Edge ideas
- Compare NWS/GFS/HRRR point forecasts or live station observations against Kalshi order books.
- Station mismatch is a known source of cross-venue divergence.
- Intraday running high/low vs. final CLI can create late-day opportunities.

## OSIRIS relevance
- Weather layers and severe events for context.
- Wind/rain data for qualitative confirmation.
- Less direct than dedicated NWS or model APIs for pure temperature edges.

## Next steps
- Build station-to-market mapping.
- Script that pulls live METAR / CLI status for key cities and scores open brackets.
