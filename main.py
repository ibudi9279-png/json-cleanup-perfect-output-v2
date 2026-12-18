"""Write the judged entry: a Node.js 22 JSON-cleanup program.

Candidate selection (drafted ~10 variants, picked for correctness first,
then efficiency, then clarity):
- Object-as-dictionary keyed by id: rejected, keys coerce to strings and
  integer-like keys reorder; a Map keeps ids numeric (-0 equals 0).
- Set of seen ids plus a filtered array: correct, but two structures and
  a second pass; one Map does the indexing in a single pass.
- Streaming stdin chunk by chunk: needless machinery when the whole input
  must be parsed as one JSON array anyway; readFileSync(0) is one read.
- Sort comparator a.id - b.id: sign-safe for safe integers, but reads as
  float arithmetic; a ternary comparator is plainly exact for negatives
  and ids up to Number.MAX_SAFE_INTEGER, and never string-sorts.
- Rebuilding each record field by field: risks dropping fields; keeping
  the first record object itself preserves every field, nested values
  and unicode strings untouched. Later duplicates are dropped whole.
- console.log(JSON.stringify(...)): adds a trailing newline; the spec
  wants exactly the JSON array, so process.stdout.write with no newline.
Chosen: one-pass Map (first record wins), ternary numeric sort, single
JSON.stringify to stdout. Empty input naturally yields [].
"""

import os
import sys

ENTRY = """// JSON cleanup: first record per id wins, sorted by numeric id.
// Node.js 22, standard library only. Reads stdin, writes stdout.
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: a Map keys ids as numbers (no string coercion, -0 equals 0).
// Keeping only the first sighting preserves that record untouched, every
// field included; later duplicates with different data drop whole.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Ternary comparator, never subtraction or string order: exact for
// negatives and for ids up to Number.MAX_SAFE_INTEGER.
const sorted = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Exactly the resulting JSON array: no logging, no trailing noise.
// An empty input array stays an empty output array.
process.stdout.write(JSON.stringify(sorted));"""


def main() -> int:
    # Gate guard: 1-1000 non-blank characters, no trailing newline, and
    # the program must visibly read stdin, index by id and write stdout
    # with no console noise that would pollute the JSON output.
    required = ("readFileSync(0", "new Map()", "process.stdout.write")
    if (
        not (1 <= len(ENTRY) <= 1000)
        or not ENTRY.strip()
        or ENTRY.endswith("\n")
        or "console." in ENTRY
        or not all(token in ENTRY for token in required)
    ):
        print("entry violates gate or program shape", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
