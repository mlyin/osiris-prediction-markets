# Live Signal Tracker

A Grok automation named **osiris-kalshi-signals-tracker** is now running.

- Cadence: every hour
- Timezone: America/New_York
- Notification: default (app + email)

It checks:
1. OSIRIS earthquakes (M ≥ 5.0) + open Kalshi `KXBIGGESTQUAKE` ladder
2. Key Kalshi weather series (NYC, Chicago, Miami daily highs)
3. Brief fires / stats context

If an actionable signal is found it starts the reply with `ALERT:` so it stands out. Otherwise it reports “No new signals this check.”

Task ID: `10c47e3c-7bf1-4c40-992d-78863aea4208`

You can pause/resume or view results from the Automations settings.
