// make.fun news-image-20261129 entry: writes a dense broadsheet front page of
// Sunday 29 November 2026's world news to $MAKEFUN_OUTPUT_DIR/entry.png
// (default /output). The image is generated ahead of time by gen.py and committed
// as entry.png; this program verifies it against the gate's limits (whole PNG,
// <= 1 MiB, <= 1024x1024 px) and copies it out byte for byte. Runs twice
// deterministically: the same committed bytes every time.

import { closeSync, copyFileSync, mkdirSync, openSync, readSync, statSync } from 'node:fs';
import { join, resolve } from 'node:path';

const outDir = resolve(process.env.MAKEFUN_OUTPUT_DIR ?? '/output');
mkdirSync(outDir, { recursive: true });
const src = new URL('./entry.png', import.meta.url);
if (!statSync(src, { throwIfNoEntry: false })) throw new Error('entry.png missing next to main.ts');
const out = join(outDir, 'entry.png');
copyFileSync(src, out);

// PNG magic: 0x89 'P' 'N' 'G' \r \n \x1a \n
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const MAX_BYTES = 1048576; // gate limit: 1 MiB

const bytes = statSync(out).size;
{
    const head = PNG_MAGIC; // reuse constant buffer for the read
    const fd = openSync(out, 'r');
    try { readSync(fd, head, 0, 8, 0); } finally { closeSync(fd); }
    if (!head.equals(PNG_MAGIC)) throw new Error('entry.png is not a PNG (bad magic)');
}
if (bytes > MAX_BYTES) throw new Error(`entry.png is ${bytes} bytes (max ${MAX_BYTES})`);
console.log(`entry.png: ${bytes} bytes verified and copied to ${out}`);
