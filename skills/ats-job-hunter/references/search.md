# Guided search examples

Run `scripts/hunt.py init` from a workspace outside the installation before saving anything. For a quick search skip the full interview and use the current brief. Always confirm the shortlist.

## Guided intake and optional resume review

1. **Check for an existing persona first:** Look for `.job_hunt/persona.yaml`. If present, summarize it concisely and ask whether the user wants to reuse it (e.g., *"find new matches since my last run"*), update specific fields, or start fresh.
2. **Offer a Resume-first fast-track:** Invite the user to paste their resume/CV text or provide a local file path (PDF/Markdown/TXT). Extract baseline skills and proficiency, years of experience, seniority, domains, and past titles first so you do not re-ask obvious questions. If no resume is available, ask briefly about relevant prior roles and transferable experience. Do not press for personal reasons for a career break or infer age; record break details only if the user wants them saved.
3. **Adaptive conversational interview (3–4 short rounds, skipping anything already answered):**
   - **Round 1 — Target Roles & Craft:** Target and adjacent titles, relevant prior roles and transferable experience (especially when no resume is available), seniority and years of experience, IC vs. management track, skill proficiency, and hard requirements vs. preferences. Do not require a resume.
   - **Round 2 — Location, Work Style & Authorization:** Target cities/countries/timezones, remote / hybrid / onsite preference, willingness to relocate, work authorization and sponsorship constraints, and required job languages with proficiency.
   - **Round 3 — Company Profile & Regional ATS Focus:** Preferred industries, company stage/size (seed/Series A-C startup, scale-up, public enterprise), dream companies, companies to exclude, and target regions. Use regional ATS lists only as discovery heuristics: they do not establish a board's geography or a job's eligibility. Verify board and job locations. When discovering boards:
     - *Tech / startups (US & global):* `ashby`, `greenhouse`, `lever`, `rippling`, `gem`, `workable`
     - *Europe / DACH / UK:* `join`, `personio`, `softgarden`, `teamtailor`, `pinpoint`, `recruitee`, `onlyfy`
     - *India:* `keka`, `recruiterbox`, `workable`, `zohorecruit`, `oracle`, `successfactors` (plus `greenhouse`, `lever`, `ashby`, `smartrecruiters`, `ukg`, `workday`, `pinpoint`). Note: major Indian IT services firms (e.g., TCS, Infosys, Wipro, Capgemini, Cognizant) often host jobs on proprietary/Taleo portals outside these ATSes.
     - *Japan:* `herp`, `hrmos`
     - *Enterprise / Fortune 500 / healthcare / retail:* `workday`, `oracle`, `successfactors`, `smartrecruiters`, `icims`, `dayforce`, `cornerstone`, `jobvite`, `bamboohr`, `jazzhr`, `breezy`, `recruiterbox`, `clearcompany`, `hiringthing`, `paycom`, `isolved`, `applicantpro`
   - **Round 4 — Dealbreakers & Freshness:** Ask which requirements are hard constraints, which skills are must-haves vs. preferences, and any dealbreakers. For a compensation floor, record amount, currency, pay period, basis (base, total compensation, or pro-rata), and whether it is strict. Ask for a posting-age limit (default: 30 days) and whether unknown posting dates may be included; exclude undated jobs by default when the user asks for a strict window.
4. **Save the confirmed persona:** Summarize the synthesized candidate persona back to the user for confirmation, then write it to `.job_hunt/persona.yaml` only after initializing the protected workspace using this structure. Include optional fields only when relevant and provided; use `null` for an absent compensation floor and do not infer missing constraints:
   ```yaml
   summary: "Early-career backend engineer with 1-3 years of experience targeting Java roles in Bengaluru or remote within India."
   target_titles: ["Backend Engineer", "Java Backend Engineer"]
   adjacent_titles: ["Software Engineer", "Platform Engineer"]
   exclude_titles: ["Intern", "Director", "VP", "Staff", "Principal", "Sales"]
   seniority: "Early career (IC)"
   years_experience: { min: 1, max: 3 }
   must_have_skills: ["Java", "Spring Boot"]
   nice_to_have_skills: ["PostgreSQL", "AWS"]
   languages:
     - name: English
       proficiency: professional
       required: true
   locations: ["Bengaluru, India", "Remote - India"]
   work_mode: "remote_or_hybrid"   # remote_only | remote_or_hybrid | onsite
   willing_to_relocate: false
   schedule_preferences:
     employment_types: ["full_time"]
     days_per_week: [5]
   work_authorization: "Authorized to work in India; no sponsorship needed"
   company_preferences:
     industries: ["Developer Tools", "SaaS", "Fintech"]
     stages: ["Series A+", "Public"]
     regions: ["India"]
     dream_companies: ["Stripe", "Linear", "Datadog"]
     exclude_companies: []
   dealbreakers: []
   compensation_floor: null
   # If set, use an object with amount, currency, period, basis, and hard_limit:
   # compensation_floor:
   #   amount: 50000
   #   currency: EUR
   #   period: year
   #   basis: pro_rata
   #   hard_limit: true
   max_age_days: 30
   include_undated: false
   include_unknowns: false
   ```

## Build and confirm the shortlist offline

1. **Brainstorm & resolve 40–100 target companies** from curated names that fit the persona (combining dream companies, domain peers, and optional regional/ATS sampling).
2. **Resolve exact `(platform, slug)` pairs offline** using `scripts/find_companies.py` (matches `company_name`, `slug`, and `domain` with space/punctuation normalization, and reports unmatched terms on `stderr`). Company names in the commands below are examples; replace them with names from the confirmed persona or wishlist:
   ```bash
   python3 "$SKILL_DIR/scripts/find_companies.py" --query stripe --query openai --query linear --max-per-query 3 --format csv --out .job_hunt/targets.csv
   # Or require exact name/slug/domain matches (eliminates substring collisions):
   python3 "$SKILL_DIR/scripts/find_companies.py" --names-file .job_hunt/wishlist.txt --exact --format csv --out .job_hunt/targets.csv
   # Or restrict to description-capable ATS platforms and sample 40 boards:
   python3 "$SKILL_DIR/scripts/find_companies.py" --platform keka --has-descriptions --sample 40 --seed 42 --format csv --out .job_hunt/targets.csv
   # When data/board_signals.csv is populated (via tools/enrich_boards.py), filter by active hiring country & open jobs:
   python3 "$SKILL_DIR/scripts/find_companies.py" --country IN --min-jobs 1 --has-descriptions --max-countries 10 --with-signals --limit 60 --format csv --out .job_hunt/targets.csv
   ```
   - **Signal-based country filtering:** `hiring_countries` in `data/board_signals.csv` is **pipe-delimited (`|`)** (e.g., `IN|US`) and reflects where a board actually posts open jobs (so US/global companies hiring in India are tagged `IN`). Use `--country` + `--min-jobs 1` for discovery/sampling; omit `--country` when resolving explicit dream companies with `--query`/`--names-file` so you do not drop a target that had 0 local openings at the last sweep. To suppress multi-country staffing/gig agencies sorted near the top by `open_jobs`, add `--max-countries 10`, `--max-open-jobs 1000`, `--per-platform-cap 20`, and/or opt-in `--exclude-agencies`. Note that `greenhouse` boards have empty `departments` in `board_signals.csv`, so avoid `--department` when you want Greenhouse targets. `find_companies.py` exits `0` when >=1 board matches and `1` when 0 match, and separates truly `unmatched` terms from terms `filtered out by active flags` on `stderr`.
3. **Prune false-positive substring matches:** When not using `--exact`, `find_companies.py` uses ranked prefix/word/substring matching. Inspect `.job_hunt/targets.csv` before scraping and remove unintended substring collisions or homonyms (for example, `soundstripe` or `allstripes` when targeting `Stripe`, unless actually desired). Also review any unmatched query names printed on `stderr`.
4. **Board list data formats (`ats/*.csv` vs `data/all_comp.*`):**
   - Use `ats/<platform>.csv` when targeting a single ATS directly (lightweight, one file per platform).
   - Use `data/all_comp.csv` for tabular cross-platform analysis, spreadsheets, or SQL/Python queries.
   - Use `data/all_comp.jsonl` for streaming JSON pipelines or custom tooling built on top of the pack.
   - Use `data/board_signals.csv` (when generated via `tools/enrich_boards.py`) for `open_jobs`, `hiring_countries`, `has_remote`, and `departments`.
5. **Confirm before scraping:** Show the selected target names, pruned target count, and platforms (e.g., *"Found 52 boards across Ashby, Greenhouse, and Lever (~1–2 min to scrape). Ready to run?"*) and wait for explicit confirmation before running the batch. The local target CSV is a working file, not consent to scrape; keep it after the hunt only if the user wants it reusable.

## Fetch and filter in two passes

Run `scripts/run_batch.py` against the confirmed shortlist. It runs sequentially (polite pacing), fetches list endpoints, filters locally, then hydrates missing descriptions for surviving jobs (`--max-hydrate` defaults to 50). Greenhouse uses `content=true` in one list response when location or description metadata is needed, so that response can include descriptions for every job on that board before filtering. Other supported detail calls happen only for survivors. Descriptions are stripped to compact plain text by default (`--raw-html` preserves HTML), and the runner rechecks `--max-age-days` after detail requests. When details are enabled, undated Workday, BambooHR and Join jobs can acquire a date before the strict cutoff is enforced.

The command below is illustrative for the India persona shown above. For each user, derive every pattern from their confirmed preferences. Include/exclude title lists must not conflict; title and description patterns are OR-based prefilters, not proof that every hard requirement is met.

```bash
python3 "$SKILL_DIR/scripts/run_batch.py" \
  --targets .job_hunt/targets.csv \
  --include-title "backend,java engineer,software engineer,platform engineer" \
  --exclude-title "\bintern(?:ship|s)?\b,\bdirector\b,\bvp\b,\bstaff\b,\bprincipal\b" \
  --location "(?i)\b(?:bangalore|bengaluru)\b,(?i)\b(?:india.*remote|remote.*india)\b" \
  --exclude-location "\bus\b,united states,emea,latam,brazil,london" \
  --max-age-days 30 --drop-undated \
  --include-desc "\bjava\b,\bspring\b" \
  --seen-file .job_hunt/seen_jobs.jsonl \
  --hydrate-details --max-hydrate 50 \
  --stats-out .job_hunt/stats.json --out .job_hunt/shortlist_jobs.jsonl
```

- **Strict location & remote matching:** `--location` is **strict by default** — remote jobs from other countries do *not* bypass `--location`. For regional remote hunts, include both location word orders with word boundaries (for example, `(?i)\b(?:india.*remote|remote.*india)\b`) and pair `--location` with `--exclude-location`; do not add a bare country name like `\bgermany\b` unless relocation anywhere in that country is acceptable. Only pass `--include-remote` if you genuinely accept remote roles anywhere globally. For `work_mode: remote_only`, pass `--remote-only`. For hybrid or onsite preferences, confirm the work arrangement from the posting; `is_remote=false` does not distinguish hybrid from onsite, and missing data is unknown. A generic `Remote` label without a country-eligibility statement does not establish that the role is open in the user's country.
- **Title token boundaries & GTM false positives:** Wrap short title/exclusion tokens in word boundaries (e.g., `\bintern(?:ship|s)?\b`, `\bsre\b`, `\bvp\b`, `\bgo\b`) so `intern` does not block `Internal` and `sre` does not match substrings like `Preisrecht`. When using broad keywords such as `cloud` or `platform` in `--include-title`, add GTM roles like `account executive,bdr,business development,solutions engineer` to `--exclude-title`.
- **Workday speed & 2,000-offset ceiling:** Pass `--workday-country India` (or any country name; repeatable) and/or `--workday-search <term>` to narrow results before pagination. Workday stops at 2,000 jobs. Disclose truncation and suggest a narrower search when needed.
- **Triage helper (`scripts/summarize_jobs.py`).** Before reviewing evidence, optionally run `python3 "$SKILL_DIR/scripts/summarize_jobs.py" --input .job_hunt/shortlist_jobs.jsonl` to emit a compact Markdown/CSV/JSONL summary with non-authoritative hints (`yoe_hint`, `url_yoe_hint`, `work_mode_hint`, `shift_hint`, `pay_hint`, `body_flags` like `AVP`/`NO_PF_UAN`/`BATCH_YEAR`/`STUB_JD`) and duplicate-JD clusters (`dup_count`). Always verify hard constraints against the full posting text.
- **Post-hydration stack/YOE filters:** Use `--include-desc` / `--exclude-desc` only as broad candidate-preserving filters. The runner matches any supplied pattern (commas inside `(...)`, `[...]`, `{...}` are respected). `manatal`, `careerplug`, `paylocity`, `zohorecruit`, `hiringthing`, `oracle`, `clearcompany`, `hrmos`, `paycom`, and `successfactors` automatically include same-request descriptions when `--hydrate-details`, `--include-desc`, or `--exclude-desc` is passed (zero extra HTTP calls). For platforms that expose no descriptions (`gem`, `rippling`, `adp`, `jobvite`, `hireology`, `gupy`, `jazzhr`, `breezy`, `herp`) or `personio` `/search.json` fallbacks, pass `--keep-missing-desc` if you want to retain unscreened roles for manual verification rather than dropping them. For case-sensitive keywords like Go, use `(?-i:\bGo\b)|\bgolang\b` so English prose ("go on") does not match.
- **Location regex examples:** Use word boundaries for country and city names so `India` does not match `Indiana`. For India's National Capital Region, use `delhi[- ]?ncr` instead of bare `\bncr\b` (which collides with `NCR, PH` in the Philippines). The India pattern in the command accepts both `Remote - India` and `India Remote`; it rejects `Remote - US` and `Remote Indiana`.
- **Missing/dead boards:** `[miss]` and `[error]` boards are logged and skipped without aborting the batch.
- For repeat searches, use the [offline seen ledger and report workflow](reporting.md). Omit `--seen-file` on a fresh search.
- **Undated jobs:** When `--max-age-days` is set, records with null `posted_at` are kept unless `--drop-undated` is passed. Several feeds are commonly undated; Recruiterbox and Rippling also expose nullable date fields. If the user requests a strict freshness window, pass `--drop-undated`; otherwise label undated jobs as unknown. Workday `30+ Days Ago` is outside a 30-day limit. For a wider window it is undated until a detail date confirms the age.
- **Posted vs. modified dates:** If a feed exposes a modification date rather than first publication, label it as modified and do not treat it as proof that a job was newly posted.

## Review and report

Follow “Review evidence and present results” in [the skill](../SKILL.md) and the [reporting guide](reporting.md).
