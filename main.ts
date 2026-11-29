// makefun-news-20261128 — entrypoint (Node stdlib only, no network).
// Copies the pre-rendered front page (entry.png, produced at build time by
// draw.py) into the grader's output directory.
//
// Usage:  MAKEFUN_OUTPUT_DIR=<dir> node main.ts
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const OUT = process.env.MAKEFUN_OUTPUT_DIR;
if (!OUT) {
  console.error("MAKEFUN_OUTPUT_DIR is not set");
  process.exit(1);
}

// Never remove the output directory itself; only ensure it exists.
mkdirSync(OUT, { recursive: true });

const src = join(HERE, "entry.png");
if (!existsSync(src)) {
  console.error("entry.png is missing next to main.ts");
  process.exit(1);
}

copyFileSync(src, join(OUT, "entry.png"));
console.log("wrote entry.png to", OUT);
// The image is the whole entry: a 1024x1024 newspaper front page,
// "THE WORLD TODAY — Saturday 28 November 2026", summarising that day's
// world news in 36 stories across 7 sections.
