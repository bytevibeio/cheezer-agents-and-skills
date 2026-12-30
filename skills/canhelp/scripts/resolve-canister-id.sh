#!/bin/bash
# Changed by Cheezer AI, 2026-12-29: repaired after a test run
set -euo pipefail

INPUT="${1:?Usage: resolve-canister-id.sh <canister-id-or-name>}"

# Principal: Base32(CRC32 · blob) grouped into 5-char chunks separated by dashes.
# Each group is exactly 5 base32 chars -- a-z and 2-7 per RFC 4648, so 0, 1, 8 and 9
# never occur -- except the last group, which is 1-5 chars.
# Max 63 chars (29-byte blob → 53 base32 chars + 10 dashes). Must have at least 2 groups.
if [[ ${#INPUT} -le 63 && "$INPUT" =~ ^[a-z2-7]{5}(-[a-z2-7]{5})*(-[a-z2-7]{1,5})$ ]]; then
    if python3 -c '
import base64, sys, zlib
s = sys.argv[1].replace("-", "").upper()
raw = base64.b32decode(s + "=" * (-len(s) % 8))
canonical = base64.b32encode(raw).decode().rstrip("=") == s
sys.exit(0 if len(raw) >= 4 and canonical and zlib.crc32(raw[4:]) & 0xffffffff == int.from_bytes(raw[:4], "big") else 1)
' "$INPUT" 2>/dev/null; then
        echo "$INPUT"
        exit 0
    fi
fi

# Otherwise, query IC Dashboard API for name-based lookup
QUERY=$(python3 -c "import urllib.parse, sys; print(urllib.parse.quote(sys.argv[1]))" "$INPUT")
RESPONSE=$(curl -sf "https://ic-api.internetcomputer.org/api/v4/canisters?format=json&has_name=true&query=${QUERY}&limit=50")

python3 -c "
import sys, json
data = json.load(sys.stdin)
entries = data.get('data', [])
if not entries:
    print('Error: no canister found matching \"$INPUT\"', file=sys.stderr)
    sys.exit(1)
for e in entries:
    print(f\"{e['canister_id']}  {e.get('name', 'N/A')}\")
" <<< "$RESPONSE"
