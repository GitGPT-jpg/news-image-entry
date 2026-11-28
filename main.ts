// News-image entry: "THE WORLD TODAY — Friday, 27 November 2026".
// A program that writes one image to /output/entry.png (Node 22, stdlib
// only). The front page is drawn by render.py in this repository and held
// here as entry.png; this program copies it to the output directory and
// checks the bytes it writes are a whole PNG inside the gate's limits
// (at most 1 MiB, at most 1024 by 1024 pixels).
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join } from 'node:path';

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const SRC = new URL('./entry.png', import.meta.url);
const DEST = join(OUT_DIR, 'entry.png');

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, DEST);

// Whole-PNG check: signature, then IHDR width/height, then size cap,
// then the trailing IEND chunk, so a truncated file is refused.
const bytes = readFileSync(DEST);
const PNG_SIG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!bytes.subarray(0, 8).equals(PNG_SIG)) {
  throw new Error('entry.png is not a PNG');
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
const size = statSync(DEST).size;
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
}
if (size > 1048576) {
  throw new Error(`entry.png is ${size} bytes, over the 1 MiB cap`);
}
const IEND = Buffer.from([0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4e, 0x44,
  0xae, 0x42, 0x60, 0x82]);
if (!bytes.subarray(size - 12).equals(IEND)) {
  throw new Error('entry.png is truncated: no IEND chunk at the end');
}
console.log(`wrote ${DEST}: ${width}x${height}, ${size} bytes, ` +
  `sha256 ${createHash('sha256').update(bytes).digest('hex').slice(0, 16)}…`);
