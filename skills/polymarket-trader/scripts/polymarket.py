#!/usr/bin/env python3
# Changed by Cheezer AI, 2026-12-29: reads Polymarket's public API directly, so no keys and no other packages are needed
"""Read Polymarket prediction markets. Read-only: it never trades and needs no account.

Usage:
    python3 polymarket.py trending
    python3 polymarket.py crypto
    python3 polymarket.py politics
    python3 polymarket.py search "<query>"
    python3 polymarket.py category <name>

Options: --limit N (events, default 10), --markets N (markets per event, default 5), --json
"""

import argparse
import gzip
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://gamma-api.polymarket.com"
SITE = "https://polymarket.com/event/"
HIDE_FROM_NEW = 102169  # Polymarket's own tag for bets that run for a few minutes

# Category name -> tag on Polymarket. "trending" and "new" are sort orders, not tags.
CATEGORIES = {
    "trending": None,
    "new": None,
    "politics": "politics",
    "crypto": "crypto",
    "tech": "tech",
    "culture": "pop-culture",
    "sports": "sports",
    "world": "world",
    "economy": "economy",
    "trump": "trump",
    "elections": "elections",
}


class ApiError(Exception):
    pass


def fetch(path, **params):
    url = f"{API}{path}?{urllib.parse.urlencode(params)}"
    request = urllib.request.Request(url, headers={
        "User-Agent": "polymarket-trader-skill", "Accept": "application/json", "Accept-Encoding": "gzip"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:  # nosec B310 - only the fixed https addresses above
            data = response.read()
            if response.headers.get("Content-Encoding") == "gzip":
                data = gzip.decompress(data)
            return json.loads(data)
    except urllib.error.HTTPError as error:
        raise ApiError(f"Polymarket answered with HTTP {error.code}") from error
    except OSError as error:
        raise ApiError(f"Polymarket could not be reached: {getattr(error, 'reason', error)}") from error
    except ValueError as error:
        raise ApiError("Polymarket sent an answer that is not JSON") from error


def number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def as_list(value):
    """The API sends outcomes and prices as JSON inside a string."""
    if isinstance(value, str):
        try:
            value = json.loads(value)
        except ValueError:
            return []
    return value if isinstance(value, list) else []


def simplify(event):
    markets = []
    for market in event.get("markets") or []:
        if market.get("closed") or market.get("active") is False:
            continue
        prices = [number(price) for price in as_list(market.get("outcomePrices"))]
        outcomes = [str(name) for name in as_list(market.get("outcomes"))]
        if not prices or len(prices) != len(outcomes):
            continue
        markets.append({
            "question": market.get("groupItemTitle") or market.get("question") or "",
            "prices": dict(zip(outcomes, prices)),
            "volume": number(market.get("volume")),
            "liquidity": number(market.get("liquidity")),
            "end": (market.get("endDate") or "")[:10],
        })
    markets.sort(key=lambda market: market["volume"], reverse=True)
    return {
        "title": event.get("title") or "",
        "url": SITE + str(event.get("slug") or ""),
        "volume": number(event.get("volume")),
        "volume_24h": number(event.get("volume24hr")),
        "liquidity": number(event.get("liquidity")),
        "end": (event.get("endDate") or "")[:10],
        "markets": markets,
    }


def get_category(name, limit):
    tag = CATEGORIES[name]
    params = {"active": "true", "closed": "false", "ascending": "false", "limit": limit, "order": "volume24hr"}
    if tag:
        params["tag_slug"] = tag
    if name == "new":
        params.update(order="createdAt", exclude_tag_id=HIDE_FROM_NEW)
    events = fetch("/events", **params)
    if not isinstance(events, list):
        raise ApiError("Polymarket sent an unexpected answer")
    return [simplify(event) for event in events]


def search(query, limit):
    answer = fetch("/public-search", q=query, limit_per_type=limit, events_status="active")
    events = (answer.get("events") if isinstance(answer, dict) else None) or []
    return [simplify(event) for event in events if not event.get("closed")][:limit]


def show(title, events, per_event):
    print(f"## {title}\n")
    if not events:
        print("No open markets found.")
        return
    for event in events:
        print(f"### {event['title']}")
        print(f"Volume ${event['volume']:,.0f} (24h ${event['volume_24h']:,.0f}) | Liquidity ${event['liquidity']:,.0f} | Ends {event['end'] or 'open'}")
        print(event["url"])
        for market in event["markets"][:per_event]:
            prices = " / ".join(f"{name.upper() if name in ('Yes', 'No') else name} {price:.3f}" for name, price in market["prices"].items())
            print(f"- {market['question']}: {prices} | Volume ${market['volume']:,.0f}")
        hidden = len(event["markets"]) - per_event
        if hidden > 0:
            print(f"- ... and {hidden} more")
        print()


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Read Polymarket prediction markets (read-only)")
    parser.add_argument("command", choices=["trending", "crypto", "politics", "search", "category"])
    parser.add_argument("args", nargs="*", help="search text or category name")
    parser.add_argument("--limit", type=int, default=10, choices=range(1, 51), metavar="1-50")
    parser.add_argument("--markets", type=int, default=5, choices=range(1, 101), metavar="1-100")
    parser.add_argument("--json", action="store_true", help="print the data as JSON")
    args = parser.parse_args()
    text = " ".join(args.args).strip()

    try:
        if args.command == "search":
            if not text:
                parser.error('search needs a text, for example: search "bitcoin"')
            title, events = f'Polymarket Search: "{text}"', search(text, args.limit)
        else:
            name = text.lower() if args.command == "category" else args.command
            if name not in CATEGORIES:
                parser.error(f"unknown category. Choose one of: {', '.join(CATEGORIES)}")
            title, events = f"Polymarket {name.title()} Markets", get_category(name, args.limit)
    except ApiError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(events, ensure_ascii=False, indent=2))
    else:
        show(title, events, args.markets)
    return 0


if __name__ == "__main__":
    sys.exit(main())
