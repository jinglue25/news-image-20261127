import { execFileSync } from 'node:child_process';
import { copyFileSync, existsSync, mkdirSync, statSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = dirname(fileURLToPath(import.meta.url));
const source = join(root, 'entry.png');
const outputDir = resolve(process.env.MAKEFUN_OUTPUT_DIR || '/output');
const destination = join(outputDir, 'entry.png');

execFileSync('python3', [join(root, 'draw.py'), source], { stdio: 'inherit' });

if (!existsSync(source)) {
  throw new Error('draw.py did not create entry.png');
}
if (statSync(source).size > 1024 * 1024) {
  throw new Error('entry.png exceeds the 1 MiB limit');
}

mkdirSync(outputDir, { recursive: true });
if (resolve(source) !== destination) {
  copyFileSync(source, destination);
}
console.log(`Created ${destination}`);
