// news-image-20261203 — make.fun program/v1 entry (Node 22, stdlib only).
//
// What it does: the entry image lives next to this file as entry.png
// (a 1024x1024 PNG drawn by the build session for 3 December 2026),
// and this program copies it, byte for byte, to the grader's output
// directory. No network, no drawing at run time, no surprises: the
// same input file always produces the same output bytes.
//
// Local check:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// The grader sets no MAKEFUN_OUTPUT_DIR and the image lands in /output.

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// The image sits beside this file in the repository.
const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

// The grader writes to /output; a local run can point elsewhere.
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

// A quick sanity read before copying: the file must be a whole PNG
// (magic bytes + IHDR) and inside the gate's caps, 1 MiB and 1024x1024.
// The gate itself makes the final call; this only fails loudly here
// instead of shipping a broken picture.
const bytes = readFileSync(source);
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const looksPng =
  bytes.length >= 24 && pngMagic.every((v, i) => bytes[i] === v);
if (!looksPng) {
  throw new Error("entry.png is not a PNG file");
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (bytes.length > 1048576) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);
}
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

// Confirm the copy landed byte for byte, so a silent short or
// corrupted write cannot pass unnoticed.
const copied = readFileSync(target);
if (!copied.equals(bytes)) {
  throw new Error("copied entry.png differs from the source");
}
console.log(`copied entry.png (${bytes.length} bytes, ${width}x${height})`);
