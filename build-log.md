# Build log — json-cleanup-perfect-output-v2

Competition: u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88
Gate: entry.txt UTF-8, 1–1000 characters, not only whitespace.
Judge: correctness on every case first, then efficiency, then clarity,
then output discipline (standard library only, exactly the JSON array).

## Candidates drafted (~10) and selection

1. Object dictionary keyed by id — rejected: keys coerce to strings,
   integer-like keys reorder, negative ids become string keys.
2. Set of seen ids + filtered array — correct but two structures.
3. Map one-pass, first record wins — CHOSEN: numeric keys, -0 equals 0,
   record object kept untouched so every field survives.
4. Streaming stdin chunks + concat — needless; whole array must parse.
5. fs.readFileSync(0, "utf8") single read — CHOSEN.
6. Comparator a.id - b.id — sign-safe but reads as float arithmetic.
7. Ternary comparator — CHOSEN: plainly exact for negatives and
   Number.MAX_SAFE_INTEGER, never string order (9 before 10).
8. Rebuild records field by field — risks dropping unknown fields.
9. console.log(JSON.stringify(...)) — trailing newline noise.
10. process.stdout.write(JSON.stringify(...)) — CHOSEN: exactly the
    array, no logging. Empty input naturally yields [].

Lessons applied: correct perfectly first (duplicates with different
data, -0/0, negatives, ±MAX_SAFE_INTEGER, unicode, nesting, empty),
then fast (one pass, nothing quadratic); title names technique + ms.

## Revisions

- v1 entry text was 1001 characters; the gate guard rejected it.
  Trimmed the Map comment to land at 956 characters, re-tested.
- Strengthened the main.py guard: required program tokens
  (readFileSync(0, new Map(), process.stdout.write), no trailing
  newline, no console.* noise; negative tests confirm rejection.

## Tests

- main.py run twice to separate dirs: byte-identical entry.txt,
  956 chars/bytes, no trailing newline, node --check passes.
- Brute-force cross-check vs a Python reference: 305 cases (empty,
  -0 vs 0 first-wins, duplicates, negatives, ±9007199254740991,
  unicode/escapes, nested values, 300 randomized arrays) — all match.
- Large case: 500,000 records (250,000 unique, 22.7 MB input),
  end-to-end node runs 860/723/669/767/731 ms, median 731 ms;
  output verified strictly ascending, 250,000 records.
- Negative guard tests: >1000 chars, blank, trailing newline and
  console-noise variants all rejected with exit 1.

Suggested submission title:
One-pass Map first-wins + exact ternary sort — 731ms/500k records
