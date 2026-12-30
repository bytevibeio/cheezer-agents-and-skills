#!/usr/bin/env python3
# Changed by Cheezer AI, 2026-12-29: rewritten to run on its own, without keys or other packages
"""Compare prediction markets on Polymarket and Kalshi. Read-only: it never trades and needs no account.

Usage:
    python3 trader.py compare "<topic>"
    python3 trader.py trending
    python3 trader.py analyze "<topic>"
    python3 trader.py polymarket <trending|crypto|politics|search "<query>">
    python3 trader.py kalshi <fed|economics|trending|search "<query>">

Options: --limit N (events per platform, default 5), --markets N (markets per event, default 5), --json
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import kalshi
import polymarket
import signals


def collect(sources):
    """Ask every platform on its own, so one that fails does not hide the other."""
    result, problems = {}, []
    for name, step in sources:
        try:
            result[name] = step()
        except (kalshi.ApiError, polymarket.ApiError, signals.SourceError) as error:
            result[name] = None
            problems.append(str(error))
    result["not_available"] = problems
    return result


def main():
    kalshi.utf8()
    parser = argparse.ArgumentParser(description="Prediction markets on Polymarket and Kalshi (read-only)")
    parser.add_argument("command", choices=["compare", "trending", "analyze", "polymarket", "kalshi"])
    parser.add_argument("args", nargs="*", help="topic, or the command for one platform")
    parser.add_argument("--limit", type=int, default=5, choices=range(1, 26), metavar="1-25")
    parser.add_argument("--markets", type=int, default=5, choices=range(1, 101), metavar="1-100")
    parser.add_argument("--json", action="store_true", help="print the data as JSON")
    args = parser.parse_args()
    limit, words = args.limit, args.args
    text = " ".join(words).strip()

    if args.command in ("compare", "analyze"):
        if not text:
            parser.error(f'{args.command} needs a topic, for example: {args.command} "bitcoin"')
        sources = [("kalshi", lambda: kalshi.search(text, limit)), ("polymarket", lambda: polymarket.search(text, limit))]
        if args.command == "analyze":
            sources.append(("news", lambda: signals.news(text, limit * 2, 7)))
    elif args.command == "trending":
        sources = [("kalshi", lambda: kalshi.trending(limit)), ("polymarket", lambda: polymarket.get_category("trending", limit))]
    else:
        sub, query = (words[0].lower() if words else ""), " ".join(words[1:]).strip()
        if sub == "search" and not query:
            parser.error(f'search needs a text, for example: {args.command} search "bitcoin"')
        if args.command == "kalshi":
            steps = {"fed": lambda: kalshi.fed(limit), "economics": lambda: kalshi.economics(limit),
                     "trending": lambda: kalshi.trending(limit), "search": lambda: kalshi.search(query, limit)}
        else:
            steps = {name: (lambda name=name: polymarket.get_category(name, limit)) for name in polymarket.CATEGORIES}
            steps["search"] = lambda: polymarket.search(query, limit)
        if sub not in steps:
            parser.error(f"{args.command} needs one of: {', '.join(steps)}")
        sources = [(args.command, steps[sub])]

    data = collect(sources)
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        topic = f": {text}" if args.command in ("compare", "analyze") else ""
        if data.get("kalshi") is not None:
            kalshi.show(f"Kalshi{topic}", data["kalshi"], args.markets)
        if data.get("polymarket") is not None:
            polymarket.show(f"Polymarket{topic}", data["polymarket"], args.markets)
        if data.get("news") is not None:
            signals.show_news(f"News{topic} (last 7 days)", data["news"])
        for problem in data["not_available"]:
            print(f"Not available: {problem}")
    return 1 if all(data[name] is None for name, _ in sources) else 0


if __name__ == "__main__":
    sys.exit(main())
