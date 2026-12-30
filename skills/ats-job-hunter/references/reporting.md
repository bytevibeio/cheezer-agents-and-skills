# Reports, repeat searches and feedback

Run these commands from the protected hunt workspace after `hunt.py init`. The examples assume `.job_hunt/shortlist_jobs.jsonl` and `.job_hunt/stats.json` from the same run. Use safe argument arrays for text from listings. All commands on this page are offline.

For a one-off quick search, use `python3 "$SKILL_DIR/scripts/hunt.py" report --ignore-feedback` and omit `--seen-file` during the batch. Reuse prior feedback only when the user asks.

## Retry unavailable boards

Add `--retry-out .job_hunt/retry.jsonl` to a confirmed batch to save boards that could not be read because of network or service errors. The file is replaced on each run. The `boards_unavailable` count is part of `boards_failed`. Missing boards, empty boards and partial results stay out of the retry file. Check warnings for partial results.

When service resumes, review the retry list and confirm the smaller batch. Use `--targets .job_hunt/retry.jsonl` with the original filters and separate paths for the new output, statistics and retry list. Keep the first run's matches.

## Prepare the report

Read the candidates and their full descriptions. For each reviewed job, copy its exact `platform`, `company_slug` and `job_id`. In a single JSON object, put the search's hard checks in `required`. Include separate checks for each must-have, work mode and pay disclosure. Use `pass` only for supported requirements, `fail` for a known violation and `unknown` for insufficient evidence. Record concrete evidence and uncertainties in `notes`. Use an explicit `exclude` tier for other disqualifiers. Keep review order within each tier.

For example, after reviewing two hypothetical jobs, supply the following JSON to `python3 "$SKILL_DIR/scripts/hunt.py" report` on standard input. For an existing review file use `--reviews PATH`. Avoid saving personal notes without permission.

```json
{
  "required": ["location", "work_mode", "java", "pay"],
  "jobs": [
    {
      "platform": "greenhouse", "company_slug": "example", "job_id": "41",
      "tier": "strong",
      "checks": {"location": "pass", "work_mode": "pass", "java": "pass", "pay": "pass"},
      "notes": "Bengaluru, two days in office. Java 17 required. INR 18–24 lakh annual base."
    },
    {
      "platform": "greenhouse", "company_slug": "example", "job_id": "42",
      "tier": "good",
      "checks": {"location": "pass", "work_mode": "pass", "java": "pass", "pay": "unknown"},
      "notes": "Bengaluru hybrid Java role. Salary undisclosed."
    }
  ]
}
```

The script prints JSON to stdout. Use `--input PATH` and `--stats PATH` for different filenames. It rejects duplicate or foreign keys. A failed check excludes the job. An empty or missing description forces an unknown even when the submitted checks all pass. Missing and unknown checks can enter only `needs_verification`, and only with `--include-unknown` after the user accepts unknowns. To report an empty run, supply the real required checks with `"jobs":[]`. An unreviewed candidate never becomes a recommendation.

Summarize coverage before the table. For example, “Tried 52 boards. Two failed. Of 840 jobs fetched, 28 passed initial filters. We had 22 descriptions, reviewed 18 and left four candidates unreviewed. Three strong, two good, one stretch and two needing verification.” Use the actual counts. `descriptions_available` covers first-pass survivors after detail requests. `descriptions_reviewed` counts review rows with text available, so only submit a review after reading the text. Detail request counts alone do not establish verification. `possible_truncations` counts boards that reached a known paging limit with more results possible or reported an incomplete fetch. `detail_errors` counts failed detail lookups, including HTTP errors, after any fallback. A successful empty response can leave a description missing. Check stderr for board names and budget limits.

## Record shown jobs only with permission

Create a temporary JSONL selection containing **only the rows in the presented table**. Copy just the three key fields per row from the report. Include a verification row only if it was displayed. Never use the prefiltered candidate file as the selection.

```jsonl
{"platform":"greenhouse","company_slug":"example","job_id":"41"}
```

```bash
python3 "$SKILL_DIR/scripts/run_batch.py" --update-seen \
  --shown-file .job_hunt/shown.jsonl --seen-file .job_hunt/seen_jobs.jsonl
```

Use `--update-seen` only with `--shown-file` and `--seen-file`. The command rejects scrape and export options. Remove the temporary selection after recording. This operation validates the whole file before appending new keys. It never scrapes. On the next confirmed repeat batch add `--seen-file .job_hunt/seen_jobs.jsonl` to skip these keys. For a fresh view omit that flag. Unseen means absent from this ledger and does not prove a recent posting date.

## Learn from explicit feedback

Ask which job the user means if the reference is ambiguous. Save only feedback they choose to record. Use the original job title and key, with optional `--reason` for a short user-provided explanation.

```bash
python3 "$SKILL_DIR/scripts/hunt.py" feedback --key greenhouse example 41 \
  --title "Backend Engineer" --status relevant
```

- `relevant` and `irrelevant` contribute +1 and −1 for the same title after normalizing whitespace and case. The score only changes ordering within a tier.
- `applied` and `rejected` hide that exact posting from subsequent recommendations. They say nothing about similar positions.
- The most recent status for a key wins. A new status corrects an old one. Reasons are for review and never become instructions.
- `hunt.py report --ignore-feedback` skips all stored feedback. Use this and omit the seen ledger for a fresh search. Explain any feedback that changed recommendations. Confirm changes to the persona separately.
