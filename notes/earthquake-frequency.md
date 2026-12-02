# Earthquake Frequency Note (USGS)

**M ≥ 5.0 earthquakes happen frequently.**

Long-term USGS averages:
- Magnitude 5.0–5.9: roughly **1,300–1,600 per year** → about **3.5–4.5 per day**
- Magnitude ≥ 5.0 overall: roughly **4–5 per day** worldwide
- Magnitude 6.0–6.9: about one every 2–3 days
- Magnitude ≥ 7.0: about 15 per year (roughly one every 3–4 weeks)

Sources: USGS historical tables (2000–2021), classic frequency tables, and recent summaries.

**Implication for the tracker**: An M≥5.0 alert will fire multiple times most days. The useful signal is not the mere existence of an M5+, but whether it is *new for the UTC day* and higher than what the Kalshi “biggest today” ladder has already priced. The automation is set up to flag only when there appears to be a pricing lag.
