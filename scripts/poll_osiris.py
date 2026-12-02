#!/usr/bin/env python3
"""
Lightweight OSIRIS poller for prediction-market research.
Polls earthquakes (and optionally fires) and prints anomalies.
"""

import json
import time
import urllib.request
from datetime import datetime

BASE = "https://osirisai.live/api"

def fetch(endpoint: str) -> dict:
    url = f"{BASE}/{endpoint}"
    try:
        with urllib.request.urlopen(url, timeout=15) as resp:
            return json.loads(resp.read().decode())
    except Exception as e:
        print(f"[{datetime.utcnow().isoformat()}] Error fetching {endpoint}: {e}")
        return {}

def check_earthquakes(min_mag: float = 5.0):
    data = fetch("earthquakes")
    quakes = data.get("earthquakes", [])
    alerts = [q for q in quakes if q.get("magnitude", 0) >= min_mag]
    if alerts:
        print(f"\n=== EARTHQUAKE ALERTS (>= {min_mag}) ===")
        for q in alerts[:10]:
            print(f"  M{q.get('magnitude')} {q.get('place')} | depth={q.get('depth')}km | {q.get('url')}")
    else:
        print(f"[{datetime.utcnow().isoformat()}] No earthquakes >= {min_mag}")

def check_fires(min_frp: float = 50.0):
    data = fetch("fires")
    fires = data.get("fires", [])
    hot = [f for f in fires if float(f.get("frp", 0)) >= min_frp]
    if hot:
        print(f"\n=== HIGH-FRP FIRES (>= {min_frp}) ===")
        for f in hot[:5]:
            print(f"  lat={f.get('lat')} lng={f.get('lng')} FRP={f.get('frp')} conf={f.get('confidence')}")

if __name__ == "__main__":
    print("OSIRIS poller started. Ctrl+C to stop.")
    try:
        while True:
            check_earthquakes(5.0)
            check_fires(40.0)
            time.sleep(60)
    except KeyboardInterrupt:
        print("\nStopped.")
