"""Emit the judged entry: a short Node program that dedupes CSV rows.

The bounty is a judged text contest, so this wrapper's whole job is to
place the program text below into ``entry.txt`` in the output folder.
The program itself is the entry; see README.md for the design notes.
"""

import os
from pathlib import Path

ENTRY = """\
// main.mjs - drop exact duplicate CSV rows, first occurrence wins.
// Rows compare as whole lines, never split into fields, so quoted
// commas survive untouched.  A Set keeps insertion order: the header
// prints once and every later copy of any row disappears.
import { mkdirSync, readdirSync, readFileSync, writeFileSync }
  from 'node:fs';
import { join } from 'node:path';

const IN = '/input', OUT = '/output';
mkdirSync(OUT, { recursive: true });
for (const name of readdirSync(IN)) {
  if (!name.endsWith('.in')) continue;
  const text = readFileSync(join(IN, name), 'utf8')
    .replace(/\\r(?=\\n|$)/g, '');       // CRLF (or a lone final CR) -> LF
  const rows = text.split('\\n');
  if (rows[rows.length - 1] === '') rows.pop();  // one trailing empty line
  const kept = [...new Set(rows)];       // dedupe, original order kept
  writeFileSync(join(OUT, name.slice(0, -3) + '.out'),
    kept.length === 0 ? '' : kept.join('\\n') + '\\n');
}
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
