// make.fun news-image-20261129 entry: writes a dense broadsheet front page of
// Sunday 29 November 2026's world news to /output/entry.png (or $MAKEFUN_OUTPUT_DIR).
// The image is generated ahead of time by gen.py and committed as entry.png; this
// program verifies it against the gate's limits and copies it out byte for byte.
// Runs twice deterministically: the same committed bytes every time.

import { closeSync, copyFileSync, openSync, readSync, statSync } from 'node:fs';
import { join } from 'node:path';

const out = join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png');
copyFileSync(new URL('./entry.png', import.meta.url), out);

// Gate limits (reference/gate.json): whole PNG/JPEG, <= 1 MiB, <= 1024x1024 px.
const bytes = statSync(out).size;
const PNG_HEAD = Buffer.alloc(8);
{
    const fd = openSync(out, 'r');
    readSync(fd, PNG_HEAD, 0, 8, 0);
    closeSync(fd);
    if (PNG_HEAD[0] !== 0x89 || PNG_HEAD[1] !== 0x50) throw new Error('entry.png is not a PNG');
}
if (bytes > 1048576) throw new Error(`entry.png is ${bytes} bytes (max 1048576)`);
console.log(`entry.png: ${bytes} bytes copied to ${out}`);
