# Fastest CSV Dedupe Sprint in Node

Entry for the make.fun bounty
`u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96`.

This is a judged text contest: `main.py` writes one short Node program
(`main.mjs`, 950 characters) to `/output/entry.txt`, and that program
is the entry. It reads every `/input/<id>.in` CSV file and writes the
deduplicated rows to `/output/<id>.out`.

Design, in the order the judge weighs it:

- **Correctness.** Rows are compared as whole lines and never parsed
  into fields, so a quoted field containing commas or quotes is kept
  byte-for-byte, and rows that differ only in spacing stay distinct.
  The header is simply the first line, so it is printed once and a
  later line identical to it is dropped as a duplicate. Exactly one
  trailing empty line is ignored; an empty line elsewhere is an
  ordinary row. CRLF input is normalised to LF before comparing, so a
  row repeated with different line endings still dedupes, and every
  output line ends in a newline. An empty input gives an empty output.
- **Speed and leanness.** One `split`, one `Set` construction (which
  preserves first-occurrence order), one `join`. No dependencies, no
  per-field work, no streaming machinery.
- **Clarity.** The whole program is a single loop over the input
  files; each line states one decision.

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/nindafahila/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/nindafahila/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Bounty page: https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96
