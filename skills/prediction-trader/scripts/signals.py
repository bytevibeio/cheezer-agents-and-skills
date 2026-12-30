#!/usr/bin/env python3
# Changed by Cheezer AI, 2026-12-29: rewritten to run on its own, without keys or other packages
"""Collect public social signals for crypto tokens. Read-only, needs no account.

Usage:
    python3 signals.py trending
    python3 signals.py sentiment "<token>"
    python3 signals.py news "<query>"
    python3 signals.py events "<keyword>"
    python3 signals.py analyze "<token>"

Options: --limit N (default 10), --json
"""

import argparse
import datetime
import email.utils
import gzip
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

COINGECKO = "https://api.coingecko.com/api/v3"
STOCKTWITS = "https://api.stocktwits.com/api/2/streams/symbol/"
FEAR_GREED = "https://api.alternative.me/fng/?limit=2"
NEWS = "https://news.google.com/rss/search"
BINANCE = ("https://web3.binance.com/bapi/defi/v1/public/wallet-direct/buw/wallet/market/token/pulse/social/hype/rank/"
           "leaderboard/ai?targetLanguage=en&timeRange=1&sentiment=All&socialLanguage=ALL&chainId=")
BINANCE_CHAINS = {"56": "BNB Chain", "CT_501": "Solana"}


class SourceError(Exception):
    pass


def fetch(name, url):
    request = urllib.request.Request(url, headers={"User-Agent": "social-signals-skill", "Accept": "*/*", "Accept-Encoding": "gzip"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:  # nosec B310 - only the fixed https addresses above
            data = response.read()
            if response.headers.get("Content-Encoding") == "gzip":
                data = gzip.decompress(data)
            return data
    except urllib.error.HTTPError as error:
        reason = "too many requests, try again in a minute" if error.code == 429 else f"HTTP {error.code}"
        raise SourceError(f"{name}: {reason}") from error
    except OSError as error:
        raise SourceError(f"{name} could not be reached: {getattr(error, 'reason', error)}") from error


def fetch_json(name, url):
    try:
        return json.loads(fetch(name, url))
    except ValueError as error:
        raise SourceError(f"{name} sent an answer that is not JSON") from error


def search_interest(limit):
    """What people look up most on CoinGecko."""
    tokens = []
    for entry in (fetch_json("CoinGecko", COINGECKO + "/search/trending").get("coins") or [])[:limit]:
        item = entry.get("item") or {}
        change = ((item.get("data") or {}).get("price_change_percentage_24h") or {}).get("usd")
        tokens.append({"symbol": item.get("symbol"), "name": item.get("name"), "rank": item.get("market_cap_rank"), "change_24h": change})
    return tokens


def social_buzz():
    """Most discussed names on Binance's social list, with its own sentiment and summary."""
    best, errors = {}, []
    for chain in BINANCE_CHAINS:
        try:
            rows = (fetch_json("Binance", BINANCE + chain).get("data") or {}).get("leaderBoardList") or []
        except SourceError as error:
            errors.append(error)
            continue
        for row in rows:
            info, symbol = row.get("socialHypeInfo") or {}, str((row.get("metaInfo") or {}).get("symbol") or "").upper()
            buzz = info.get("socialHype") or 0
            if symbol and buzz > best.get(symbol, {}).get("buzz", -1):
                best[symbol] = {"symbol": symbol, "buzz": buzz, "sentiment": info.get("sentiment"),
                                "topics": info.get("socialSummaryBrief"), "summary": info.get("socialSummaryDetail")}
    if errors and not best:
        raise errors[0]
    return sorted(best.values(), key=lambda row: row["buzz"], reverse=True)


def find_coin(token):
    coins = fetch_json("CoinGecko", COINGECKO + "/search?" + urllib.parse.urlencode({"query": token})).get("coins") or []
    wanted = token.lower()
    exact = [coin for coin in coins if wanted in (str(coin.get("symbol")).lower(), str(coin.get("name")).lower(), coin.get("id"))]
    ranked = sorted(exact or coins, key=lambda coin: coin.get("market_cap_rank") or 10**9)
    return ranked[0] if ranked else None


def coin_data(coin):
    data = fetch_json("CoinGecko", f"{COINGECKO}/coins/{urllib.parse.quote(coin['id'])}?localization=false&tickers=false&community_data=false&developer_data=false")
    market = data.get("market_data") or {}
    return {"name": data.get("name"), "symbol": str(data.get("symbol") or "").upper(), "rank": data.get("market_cap_rank"),
            "price_usd": (market.get("current_price") or {}).get("usd"), "change_24h": market.get("price_change_percentage_24h"),
            "change_7d": market.get("price_change_percentage_7d"), "votes_up": data.get("sentiment_votes_up_percentage"),
            "watchlists": data.get("watchlist_portfolio_users")}


def stocktwits(symbol):
    """Posts whose authors marked them as bullish or bearish themselves."""
    messages = fetch_json("StockTwits", f"{STOCKTWITS}{urllib.parse.quote(symbol)}.X.json").get("messages") or []
    labels = [((message.get("entities") or {}).get("sentiment") or {}).get("basic") for message in messages]
    bullish, bearish = labels.count("Bullish"), labels.count("Bearish")
    return {"posts": len(messages), "bullish": bullish, "bearish": bearish,
            "score": round((bullish - bearish) / (bullish + bearish), 2) if bullish + bearish else None,
            "oldest": messages[-1].get("created_at") if messages else None, "newest": messages[0].get("created_at") if messages else None}


def fear_greed():
    days = fetch_json("Fear & Greed Index", FEAR_GREED).get("data") or []
    return {"value": int(days[0]["value"]), "label": days[0]["value_classification"], "yesterday": int(days[1]["value"]) if len(days) > 1 else None} if days else None


def news(query, limit, days):
    url = NEWS + "?" + urllib.parse.urlencode({"q": f"{query} when:{days}d", "hl": "en-US", "gl": "US", "ceid": "US:en"})
    data = fetch("Google News", url)
    if b"<!DOCTYPE" in data[:300]:
        raise SourceError("Google News sent a web page instead of a feed")
    try:
        items = ET.fromstring(data).findall("./channel/item")
    except ET.ParseError as error:
        raise SourceError("Google News sent an answer that cannot be read") from error
    articles = []
    for item in items:
        source, title = item.findtext("source") or "", item.findtext("title") or ""
        try:
            date = email.utils.parsedate_to_datetime(item.findtext("pubDate") or "").astimezone(datetime.timezone.utc)
        except (TypeError, ValueError):
            continue
        if source and title.endswith(" - " + source):
            title = title[: -len(source) - 3]
        articles.append({"title": title, "source": source, "date": date.strftime("%Y-%m-%d %H:%M UTC"), "url": item.findtext("link") or ""})
    return sorted(articles, key=lambda article: article["date"], reverse=True)[:limit]


def gather(steps):
    """Run every source on its own, so one that fails does not hide the others."""
    result, problems = {}, []
    for name, step in steps:
        try:
            result[name] = step()
        except SourceError as error:
            result[name] = None
            problems.append(str(error))
    result["not_available"] = problems
    return result


def token_signals(token):
    try:
        coin = find_coin(token)
    except SourceError as error:
        coin, problem = None, str(error)
    else:
        problem = None if coin else f'CoinGecko knows no coin called "{token}"'
    symbol = str(coin["symbol"] if coin else token).upper()
    steps = [("coin", lambda: coin_data(coin))] if coin else []
    steps += [("stocktwits", lambda: stocktwits(symbol)),
              ("binance", lambda: next((row for row in social_buzz() if row["symbol"] == symbol), None)),
              ("market_mood", fear_greed)]
    result = gather(steps)
    if problem:
        result["not_available"].insert(0, problem)
    return {"token": token, "symbol": symbol, **result}


def percent(value):
    return "n/a" if value is None else f"{value:+.1f}%"


def show_token(data):
    coin, posts, buzz, mood = data.get("coin"), data.get("stocktwits"), data.get("binance"), data.get("market_mood")
    print(f"## Social Signals: {coin['name']} ({coin['symbol']}, rank {coin['rank']})\n" if coin else f"## Social Signals: {data['symbol']}\n")
    if coin:
        price = "n/a" if coin["price_usd"] is None else f"${coin['price_usd']:,.8g}"
        print(f"- Price: {price} | 24h {percent(coin['change_24h'])} | 7d {percent(coin['change_7d'])}")
        if coin["votes_up"] is not None:
            print(f"- CoinGecko votes: {coin['votes_up']:.0f}% positive")
    if posts:
        score = "no labelled posts" if posts["score"] is None else f"score {posts['score']:+.2f} (-1 bearish to +1 bullish)"
        print(f"- StockTwits: {score}, {posts['bullish']} bullish and {posts['bearish']} bearish of the last {posts['posts']} posts, since {posts['oldest'] or 'n/a'}")
    if buzz:
        print(f"- Binance social list: {buzz['sentiment']}, buzz {buzz['buzz']:,}. {buzz['summary'] or buzz['topics'] or ''}")
    elif "binance" in data and not any("Binance" in problem for problem in data["not_available"]):
        print("- Binance social list: not among the most discussed names")
    if mood:
        print(f"- Whole crypto market: Fear & Greed Index {mood['value']} of 100 ({mood['label']}), yesterday {mood['yesterday']}")
    print()


def show_news(title, articles):
    print(f"## {title}\n")
    if not articles:
        print("No news found.")
    for article in articles or []:
        print(f"- **{article['title']}** ({article['source']}, {article['date']})\n  {article['url']}")
    print()


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Public social signals for crypto tokens (read-only)")
    parser.add_argument("command", choices=["trending", "sentiment", "news", "events", "analyze"])
    parser.add_argument("args", nargs="*", help="token, search text or keyword")
    parser.add_argument("--limit", type=int, default=10, choices=range(1, 51), metavar="1-50")
    parser.add_argument("--json", action="store_true", help="print the data as JSON")
    args = parser.parse_args()
    text = " ".join(args.args).strip().lstrip("$")
    if args.command != "trending" and not text:
        parser.error(f'{args.command} needs a text, for example: {args.command} "SOL"')

    if args.command == "trending":
        data = gather([("search_interest", lambda: search_interest(args.limit)), ("social_buzz", lambda: social_buzz()[: args.limit])])
    elif args.command == "sentiment":
        data = token_signals(text)
    elif args.command == "news":
        data = gather([("news", lambda: news(text, args.limit, 7))])
    elif args.command == "events":
        data = gather([("news", lambda: news(text, args.limit, 1)),
                       ("binance", lambda: next((row for row in social_buzz() if row["symbol"] == text.upper()), None))])
    else:
        data = token_signals(text)
        more = gather([("news", lambda: news(f"{(data.get('coin') or {}).get('name') or text} crypto", args.limit, 7))])
        data["news"] = more["news"]
        data["not_available"] += more["not_available"]

    problems = data["not_available"]
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        if args.command == "trending":
            print("## Trending Tokens\n\n### Most looked up (CoinGecko)")
            for token in data["search_interest"] or []:
                print(f"- **{token['symbol']}** {token['name']} (rank {token['rank'] or 'n/a'}, 24h {percent(token['change_24h'])})")
            print("\n### Most discussed (Binance social list, tokens on BNB Chain and Solana)")
            for row in data["social_buzz"] or []:
                print(f"- **{row['symbol']}** {row['sentiment']}, buzz {row['buzz']:,}: {row['topics'] or ''}")
            print()
        elif args.command in ("sentiment", "analyze"):
            show_token(data)
        elif args.command == "events" and data.get("binance"):
            print(f"## What people discuss: {text}\n\n{data['binance']['summary']} (sentiment: {data['binance']['sentiment']})\n")
        if args.command in ("news", "events", "analyze") and data.get("news") is not None:
            show_news(f"News: {text}" + (" (last 24 hours)" if args.command == "events" else " (last 7 days)"), data["news"])
        for problem in problems:
            print(f"Not available: {problem}")
    found = [value for key, value in data.items() if key not in ("token", "symbol", "not_available") and value]
    return 0 if found or not problems else 1


if __name__ == "__main__":
    sys.exit(main())
