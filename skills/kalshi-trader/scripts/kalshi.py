#!/usr/bin/env python3
# Changed by Cheezer AI, 2026-12-29: rewritten to run on its own, without keys or other packages
"""Read Kalshi prediction markets. Read-only: it never trades and needs no account.

Usage:
    python3 kalshi.py fed [limit]
    python3 kalshi.py economics [limit]
    python3 kalshi.py trending [limit]
    python3 kalshi.py search "<query>" [limit]
    python3 kalshi.py event <ticker or text>
    python3 kalshi.py series [category]

Options: --markets N (markets per event, default 5), --json
"""

import argparse
import gzip
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.elections.kalshi.com/trade-api/v2"
# The official API has no search. This is the search of kalshi.com itself; it only supplies event tickers.
SEARCH = "https://api.elections.kalshi.com/v1/search/series"

FED_SERIES = ["KXFEDDECISION", "KXRATECUTCOUNT", "KXFED"]
ECONOMICS_SERIES = ["KXCPIYOY", "KXCPI", "KXGDP", "KXPAYROLLS", "KXU3", "KXPCECORE", "KXRECSSNBER"]


class ApiError(Exception):
    pass


def fetch(url, **params):
    if params:
        url += "?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(url, headers={
        "User-Agent": "kalshi-trader-skill", "Accept": "application/json", "Accept-Encoding": "gzip"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:  # nosec B310 - only the fixed https addresses above
            data = response.read()
            if response.headers.get("Content-Encoding") == "gzip":
                data = gzip.decompress(data)
            return json.loads(data)
    except urllib.error.HTTPError as error:
        raise ApiError(f"Kalshi answered with HTTP {error.code}") from error
    except OSError as error:
        raise ApiError(f"Kalshi could not be reached: {getattr(error, 'reason', error)}") from error
    except ValueError as error:
        raise ApiError("Kalshi sent an answer that is not JSON") from error


def number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def simplify(event):
    markets = []
    for market in event.get("markets") or []:
        if market.get("status") not in ("active", "open"):
            continue
        bid, ask = number(market.get("yes_bid_dollars")), number(market.get("yes_ask_dollars"))
        last = number(market.get("last_price_dollars"))
        # The middle of bid and ask is the better estimate, unless hardly anybody is offering.
        yes = (bid + ask) / 2 if bid > 0 and ask > 0 and ask - bid <= 0.1 else last
        markets.append({
            "ticker": market.get("ticker") or "",
            "type": market.get("strike_type") or "",
            "floor": market.get("floor_strike"),
            "cap": market.get("cap_strike"),
            "question": market.get("yes_sub_title") or market.get("title") or "",
            "yes": round(yes, 4),
            "bid": bid,
            "ask": ask,
            "volume": number(market.get("volume_fp")),
            "volume_24h": number(market.get("volume_24h_fp")),
            "close": market.get("close_time") or "",
        })
    markets.sort(key=lambda market: market["volume"], reverse=True)
    return {
        "platform": "Kalshi",
        "ticker": event.get("event_ticker") or "",
        "title": event.get("title") or "",
        "detail": event.get("sub_title") or "",
        "url": "https://kalshi.com/markets/" + str(event.get("series_ticker") or "").lower(),
        "volume": sum(market["volume"] for market in markets),
        "volume_24h": sum(market["volume_24h"] for market in markets),
        "end": min((market["close"] for market in markets if market["close"]), default="")[:10],
        "markets": markets,
    }


def series_events(tickers, limit, per_series):
    events = []
    for ticker in tickers:
        answer = fetch(API + "/events", series_ticker=ticker, status="open", with_nested_markets="true", limit=50)
        found = [event for event in map(simplify, answer.get("events") or []) if event["markets"]]
        events += sorted(found, key=lambda event: event["end"])[:per_series]
    return events[:limit]


def fed(limit=10):
    """The next Fed decisions, the expected number of cuts and the expected rate."""
    return series_events(FED_SERIES, limit, max(2, limit // 2))


def economics(limit=10):
    return series_events(ECONOMICS_SERIES, limit, 1 if limit <= len(ECONOMICS_SERIES) else 2)


def find(limit, **params):
    answer = fetch(SEARCH, page_size=min(50, limit * 2), **params)
    events = []
    for hit in answer.get("current_page") or []:
        if len(events) >= limit:
            break
        if not hit.get("event_ticker") or not hit.get("active_market_count"):
            continue
        event = simplify(fetch(API + "/events/" + urllib.parse.quote(hit["event_ticker"]), with_nested_markets="true").get("event") or {})
        if event["markets"]:
            events.append(event)
    return events


def trending(limit=10):
    return find(limit, order_by="trending")


def search(query, limit=10):
    return find(limit, query=query)


def one_event(text):
    """One event by its ticker, or the best hit of a search."""
    if "-" in text and " " not in text:
        event = simplify(fetch(API + "/events/" + urllib.parse.quote(text.upper()), with_nested_markets="true").get("event") or {})
        return event if event["markets"] else None
    return next(iter(find(1, query=text)), None)


def ladder(event):
    """For events of the kind "above 1, above 2, above 3": the chance of each range and the middle value."""
    steps = {}
    for market in event["markets"]:
        if market["type"] not in ("greater", "greater_or_equal") or not isinstance(market["floor"], (int, float)):
            return None
        steps[market["floor"]] = market
    if len(steps) < 3 or len(steps) != len(event["markets"]):
        return None
    values = sorted(steps)
    # Thinly traded steps can contradict each other. A higher threshold is never more likely than a lower one.
    chances, highest = [], 1.0
    for value in values:
        highest = min(highest, steps[value]["yes"])
        chances.append(highest)
    ranges = [{"from": None, "to": values[0], "chance": round(1 - chances[0], 4)}]
    for index in range(1, len(values)):
        ranges.append({"from": values[index - 1], "to": values[index], "chance": round(chances[index - 1] - chances[index], 4)})
    ranges.append({"from": values[-1], "to": None, "chance": round(chances[-1], 4)})
    middle = None
    for index in range(1, len(values)):
        above, below = chances[index - 1], chances[index]
        if above >= 0.5 > below:
            width = values[index] - values[index - 1]
            middle = values[index - 1] + round((above - 0.5) / (above - below) * 10) * width / 10
    return {"ranges": ranges, "middle": middle}


def plain(value):
    return f"{value:,.4f}".rstrip("0").rstrip(".")


def show_event(event):
    steps = ladder(event)
    if steps:
        event = {**event, "markets": sorted(event["markets"], key=lambda market: market["floor"])}
    else:
        event = {**event, "markets": sorted(event["markets"], key=lambda market: market["yes"], reverse=True)}
    show("Kalshi Event", [event], len(event["markets"]))
    if not steps:
        return
    print("Chance of each range (difference between neighbouring steps, 0% left out):")
    for item in steps["ranges"]:
        if item["chance"] < 0.0005:
            continue
        if item["from"] is None:
            name = f"up to {plain(item['to'])}"
        elif item["to"] is None:
            name = f"above {plain(item['from'])}"
        else:
            name = f"above {plain(item['from'])}, up to {plain(item['to'])}"
        print(f"- {name}: {item['chance'] * 100:.1f}%")
    if steps["middle"] is not None:
        print(f"\nMiddle value (50% above, 50% below): about {plain(steps['middle'])}")


def series(category="Economics"):
    return fetch(API + "/series", category=category).get("series") or []


def show(title, events, per_event=5):
    print(f"## {title}\n")
    if not events:
        print("No open markets found.")
        return
    for event in events:
        detail = f" ({event['detail']})" if event["detail"] else ""
        print(f"### {event['title']}{detail}")
        print(f"Volume {event['volume']:,.0f} contracts (24h {event['volume_24h']:,.0f}) | Closes {event['end'] or 'open'} | {event['ticker']}")
        print(event["url"])
        for market in event["markets"][:per_event]:
            print(f"- {market['question']}: YES {market['yes']:.3f} | bid {market['bid']:.3f} / ask {market['ask']:.3f} | Volume {market['volume']:,.0f}")
        hidden = len(event["markets"]) - per_event
        if hidden > 0:
            print(f"- ... and {hidden} more")
        print()


def utf8():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")


def main():
    utf8()
    parser = argparse.ArgumentParser(description="Read Kalshi prediction markets (read-only)")
    parser.add_argument("command", choices=["fed", "economics", "trending", "search", "event", "series"])
    parser.add_argument("args", nargs="*", help="search text, event ticker, category or limit")
    parser.add_argument("--markets", type=int, default=5, choices=range(1, 101), metavar="1-100")
    parser.add_argument("--json", action="store_true", help="print the data as JSON")
    args = parser.parse_args()

    words = list(args.args)
    limit = 10
    if words and words[-1].isdigit() and args.command != "event" and (args.command != "search" or len(words) > 1):
        limit = int(words.pop())
        if not 1 <= limit <= 50:
            parser.error("limit must be between 1 and 50")
    text = " ".join(words).strip()

    try:
        if args.command == "series":
            category = text or "Economics"
            found = series(category)
            if args.json:
                print(json.dumps([{"ticker": item.get("ticker"), "title": item.get("title")} for item in found], ensure_ascii=False, indent=2))
                return 0
            print(f"## Kalshi Series: {category}\n")
            for item in found[:30]:
                print(f"- **{item.get('ticker')}**: {item.get('title')}")
            print(f"\n{min(30, len(found))} of {len(found)} series shown. Categories are for example Economics, Politics, Crypto, Sports, Companies.")
            return 0
        if args.command == "event":
            if not text:
                parser.error("event needs a ticker or a text, for example: event KXCPIYOY-26DEC")
            event = one_event(text)
            if not event:
                print(f'No open event found for "{text}".')
                return 0
            if args.json:
                print(json.dumps({**event, **(ladder(event) or {})}, ensure_ascii=False, indent=2))
            else:
                show_event(event)
            return 0
        if args.command == "search":
            if not text:
                parser.error('search needs a text, for example: search "inflation"')
            title, events = f'Kalshi Search: "{text}"', search(text, limit)
        elif args.command == "fed":
            title, events = "Federal Reserve Markets (Kalshi)", fed(limit)
        elif args.command == "economics":
            title, events = "Economics Markets (Kalshi)", economics(limit)
        else:
            title, events = "Trending Markets (Kalshi)", trending(limit)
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
