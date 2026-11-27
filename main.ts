import { copyFileSync, existsSync, mkdirSync, statSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = dirname(fileURLToPath(import.meta.url));
const source = join(root, 'entry.png');
if (!existsSync(source)) {
  throw new Error('Required repository image entry.png is missing');
}
if (statSync(source).size > 1024 * 1024) {
  throw new Error('Repository image entry.png exceeds the 1 MiB limit');
}
const outputDir = resolve(process.env.MAKEFUN_OUTPUT_DIR || '/output');
const destination = join(outputDir, 'entry.png');

mkdirSync(outputDir, { recursive: true });
if (resolve(source) !== destination) copyFileSync(source, destination);
console.log(`Created ${destination}`);
