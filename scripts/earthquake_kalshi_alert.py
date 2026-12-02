#!/usr/bin/env python3
"""
Prototype: OSIRIS earthquake alert + Kalshi biggest-quake market snapshot.
Logs new M>=5.0 events and attempts to pull the corresponding Kalshi ladder.
"""

import json
import time
import urllib.request
from datetime import datetime, timezone

OSIRIS = "https://osirisai.live/api/earthquakes"
KALSHI = "https://external-api.kalshi.com/trade-api/v2/markets"

def fetch_json(url: str, timeout: int = 15) -> dict:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "osiris-research/1.0"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode())
    except Exception as e:
        print(f"[{datetime.now(timezone.utc).isoformat()}] fetch error: {e}")
        return {}

def get_biggest_quake_markets():
    """Try to locate the current day's biggest-earthquake ladder."""
    # Series ticker pattern observed: KXBIGGESTQUAKE
    url = f"{KALSHI}?series_ticker=KXBIGGESTQUAKE&status=open&limit=20"
    data = fetch_json(url)
    return data.get("markets", [])

def main():
    print("Earthquake + Kalshi prototype. Ctrl+C to stop.")
    seen = set()
    try:
        while True:
            data = fetch_json(OSIRIS)
            quakes = data.get("earthquakes", [])
            for q in quakes:
                mag = q.get("magnitude", 0)
                qid = q.get("id")
                if mag >= 5.0 and qid not in seen:
                    seen.add(qid)
                    ts = datetime.now(timezone.utc).isoformat()
                    print(f"\n*** NEW M{mag} {q.get('place')} ***")
                    print(f"  id={qid} url={q.get('url')}")
                    markets = get_biggest_quake_markets()
                    if markets:
                        print(f"  Kalshi open KXBIGGESTQUAKE markets: {len(markets)}")
                        for m in markets[:6]:
                            print(f"    {m.get('ticker')} yes_bid={m.get('yes_bid_dollars')} yes_ask={m.get('yes_ask_dollars')}")
                    else:
                        print("  No open KXBIGGESTQUAKE markets returned (or API filter miss).")
            time.sleep(45)
    except KeyboardInterrupt:
        print("\nStopped.")

if __name__ == "__main__":
    main()
