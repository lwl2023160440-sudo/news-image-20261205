// news-image-20261205 — writes entry.png to the output directory.
// Node 22, standard library only. Deterministic, offline: the image is
// the entry.png beside this file, drawn by generate.py (Pillow only).
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const src = new URL("./entry.png", import.meta.url);
const data = readFileSync(src);

// Gate self-check, written by hand: PNG magic, IHDR size, 1 MiB cap.
if (data.length < 33 || data[0] !== 0x89 || data[1] !== 0x50 ||
    data[2] !== 0x4e || data[3] !== 0x47) {
  console.error("entry.png is not a PNG file");
  process.exit(1);
}
const width = data.readUInt32BE(16);
const height = data.readUInt32BE(20);
if (data.length > 1048576) {
  console.error(`entry.png is ${data.length} bytes, over the 1 MiB cap`);
  process.exit(1);
}
if (width > 1024 || height > 1024) {
  console.error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
  process.exit(1);
}
// IHDR details: only the 8-bit truecolour, non-interlaced PNG that
// generate.py writes is a valid entry; anything else is a bad build.
const bitDepth = data[24];
const colourType = data[25];
const interlace = data[28];
if (bitDepth !== 8 || colourType !== 2 || interlace !== 0) {
  console.error(
    `entry.png IHDR is bitDepth=${bitDepth} colourType=${colourType} ` +
    `interlace=${interlace}, expected 8/2/0`);
  process.exit(1);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const outPath = join(outDir, "entry.png");
copyFileSync(src, outPath);

// Write-back check: what landed on disk must be exactly the entry.
if (!readFileSync(outPath).equals(data)) {
  console.error("Write-back check failed: entry.png on disk differs.");
  process.exit(1);
}
console.log(`Wrote ${outPath} (${width}x${height}, ${data.length} bytes)`);
