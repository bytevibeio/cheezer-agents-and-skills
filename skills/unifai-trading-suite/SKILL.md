---
name: unifai-trading-suite
description: "Overview of four skills for prediction markets and social signals (prediction-trader, polymarket-trader, kalshi-trader, social-signals), plus the source of an optional web app. Use when the user wants the whole set or the web app; for one question use the matching skill directly."
version: 1.0.0
homepage: https://github.com/zbruceli/trading
user-invocable: true
metadata: {"moltbot":{"emoji":"📈","requires":{"bins":["python3"]}}}
---

# UnifAI Trading Suite

Four skills belong together. Each one works on its own and needs no key:

| Skill | For |
|-------|-----|
| `prediction-trader` | One topic on Polymarket and Kalshi side by side |
| `polymarket-trader` | Polymarket only |
| `kalshi-trader` | Kalshi only, for example Fed decisions and inflation |
| `social-signals` | Mood, trending names and news for crypto tokens |

Use the skill that fits the question. If it is not installed, tell the user which one is missing.

## Optional: the original web app

The folders `src/`, `config/` and `tests/` hold the original app, a chat page that answers with the help of UnifAI and Gemini. Only this app needs keys: `UNIFAI_AGENT_API_KEY` and `GOOGLE_API_KEY`, both of which can cost money. The skills above do not use it. Its tests expect the four skills in a `skills/` folder and do not run as they are.

Before starting the app, ask the user, install `requirements.txt` in a virtual environment, and read `README.md`. Keep it on this computer (`127.0.0.1`): anyone who can reach the page uses the user's keys.

<!-- Changed by Cheezer AI, 2026-12-29: runs on its own, without keys -->
