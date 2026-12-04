// news-image-20261204 entrypoint: publish the pre-rendered entry.png.
//
// The image itself is built by draw.py (PIL, 1024x1024, six verified
// Friday 4 December 2026 stories). This entrypoint only moves those exact
// bytes to /output/entry.png, after checking the competition gate:
// whole PNG, at most 1 MiB, at most 1024x1024 px. No network, no randomness,
// so two runs write identical bytes.
import { readFileSync, writeFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const SRC = join(HERE, "entry.png");
const OUT_DIR = "/output";
const OUT = join(OUT_DIR, "entry.png");
const MAX_BYTES = 1024 * 1024;
const MAX_DIM = 1024;

function pngDimensions(buf: Buffer): { width: number; height: number } {
  // PNG header: 8-byte signature, then IHDR chunk; width/height are the
  // first two big-endian uint32 after the 8-byte chunk header.
  if (buf.length < 33 || buf.readUInt32BE(12) !== 0x49484452) {
    throw new Error("entry.png is not a PNG file");
  }
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

function main(): void {
  const bytes = readFileSync(SRC);
  if (bytes.length > MAX_BYTES) {
    throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB gate`);
  }
  const { width, height } = pngDimensions(bytes);
  if (width > MAX_DIM || height > MAX_DIM) {
    throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 gate`);
  }
  mkdirSync(OUT_DIR, { recursive: true });
  writeFileSync(OUT, bytes);
  const written = statSync(OUT);
  if (written.size !== bytes.length) {
    throw new Error(`short write: ${written.size} of ${bytes.length} bytes`);
  }
  process.stderr.write(
    `news-image-20261204: wrote ${width}x${height} PNG, ${bytes.length} bytes -> ${OUT}\n`,
  );
}

main();

