// News-image entry (Node 22, standard library only).
//
// The front page itself is entry.png, drawn at build time by draw_entry.py
// (a deterministic Pillow script that renders news.json into a 1024x1024
// newspaper page). This program only carries the finished image to the
// grader's output directory, so the graded run needs no fonts and no
// network, and two runs write byte-identical files.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

// The gate's limits: a whole PNG, at most 1 MiB and 1024 by 1024 pixels.
// Refuse loudly here instead of shipping a picture the gate would reject.
const bytes = readFileSync(source);
const size = statSync(source).size;
if (size > 1048576) {
  console.error(`entry.png is ${size} bytes, over the 1 MiB gate limit`);
  process.exit(1);
}

const magic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (bytes.length < 24 || !magic.every((b, i) => bytes[i] === b)) {
  console.error("entry.png is not a whole PNG");
  process.exit(1);
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  console.error(`entry.png is ${width}x${height}, over the 1024x1024 gate limit`);
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
writeFileSync(target, bytes);
console.log(`wrote ${target} (${size} bytes, ${width}x${height})`);
