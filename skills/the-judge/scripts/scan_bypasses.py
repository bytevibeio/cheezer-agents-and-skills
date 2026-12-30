#!/usr/bin/env python3
# Changed by Cheezer AI, 2026-12-29: repaired after a test run
# invariant: hits are Pass F candidates, never findings; always exit 0 so a detector cannot block the review.
import ast
import re
import sys

MARKERS = [
    ("suppression", re.compile(r"eslint-disable")),
    ("suppression", re.compile(r"@ts-(ignore|expect-error|nocheck)")),
    ("suppression", re.compile(r"#\s*noqa")),
    ("suppression", re.compile(r"#\s*type:\s*ignore")),
    ("suppression", re.compile(r"pylint:\s*disable")),
    ("suppression", re.compile(r"rubocop:\s*disable")),
    ("suppression", re.compile(r"@SuppressWarnings")),
    ("suppression", re.compile(r"//\s*nolint|\bnolint:")),
    ("suppression", re.compile(r"biome-ignore")),
    ("suppression", re.compile(r"#pragma\s+warning\s*\(?\s*disable", re.I)),
    ("test-dodge", re.compile(r"\.(only|skip)\s*\(")),
    ("test-dodge", re.compile(r"\b(xit|xdescribe|xtest)\s*\(")),
    ("test-dodge", re.compile(r"@pytest\.mark\.skip|@unittest\.skip")),
    ("test-dodge", re.compile(r"\bt\.Skip\s*\(")),
    ("hook-bypass", re.compile(r"--no-verify\b")),
    ("tls-bypass", re.compile(r"rejectUnauthorized\s*:\s*false|verify\s*=\s*False|InsecureSkipVerify|NODE_TLS_REJECT_UNAUTHORIZED")),
    ("type-bypass", re.compile(r"\bas\s+any\b|\bas\s+unknown\s+as\b")),
    ("error-swallow", re.compile(r"except(\s+\w+)?\s*:\s*pass\b|catch\s*(\([^)]*\))?\s*\{\s*\}")),
    ("unsafe-html", re.compile(r"dangerouslySetInnerHTML|bypassSecurityTrust")),
    ("sync-hack", re.compile(r"\btime\.sleep\s*\(|\bThread\.sleep\s*\(")),
]

FILE_RE = re.compile(r'^\+\+\+ (b/.*|"b/.*")\t?$')
HUNK_RE = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@")
ERROR_SWALLOW_RE = dict(MARKERS)["error-swallow"]


def main() -> int:
    path = None
    new_line = 0
    hits = 0
    added = []

    def flush_added():
        nonlocal hits
        if not added:
            return
        reported = set()
        for ln, content in added:
            for category, rx in MARKERS:
                if rx.search(content):
                    print(f"{path}:{ln}\t{category}\t{content.strip()[:160]}")
                    hits += 1
                    reported.add(ln)
                    break
        joined = "\n".join(content for _, content in added)
        for match in ERROR_SWALLOW_RE.finditer(joined):
            idx = joined.count("\n", 0, match.start())
            ln, content = added[idx]
            if ln in reported:
                continue
            print(f"{path}:{ln}\terror-swallow\t{content.strip()[:160]}")
            hits += 1
            reported.add(ln)
        added.clear()

    for raw in sys.stdin:
        line = raw.rstrip("\n")
        m = FILE_RE.match(line)
        if m:
            flush_added()
            raw_path = m.group(1).rstrip("\t")
            if raw_path.startswith('"'):
                try:
                    raw_path = ast.literal_eval(raw_path).encode("latin-1").decode("utf-8", "replace")
                except (ValueError, SyntaxError):
                    raw_path = raw_path.strip('"')
            path = raw_path[2:]
            continue
        m = HUNK_RE.match(line)
        if m:
            flush_added()
            new_line = int(m.group(1))
            continue
        if path is None or line.startswith("---"):
            continue
        if line.startswith("+"):
            content = line[1:]
            added.append((new_line, content))
            new_line += 1
        elif line.startswith("-"):
            flush_added()
            continue
        elif line.startswith("\\"):
            continue
        else:
            flush_added()
            new_line += 1
    flush_added()
    print(f"scan: {hits} candidate(s)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
