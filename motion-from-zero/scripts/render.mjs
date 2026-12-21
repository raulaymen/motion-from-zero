// node render.mjs <فولدر الفيديو> <out.mp4> [draft|standard|high]  : رندر فيديو HyperFrames
import { spawnSync } from 'node:child_process';
const [dir, out, quality = 'standard'] = process.argv.slice(2);
if (!dir || !out || !['draft', 'standard', 'high'].includes(quality)) { console.error('node render.mjs <dir> <out.mp4> [draft|standard|high]'); process.exit(2); }
const q = s => JSON.stringify(s);
const r = spawnSync(`npx hyperframes render ${q(dir)} --output ${q(out)} --quality ${quality}`, { shell: true, stdio: 'inherit' });
process.exit(r.status ?? 1);
