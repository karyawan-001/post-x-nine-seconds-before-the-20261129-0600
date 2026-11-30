import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const scriptDir = dirname(fileURLToPath(import.meta.url));
const sourcePath = join(scriptDir, "POST.json");

if (!existsSync(sourcePath) || !statSync(sourcePath).isFile()) {
  throw new Error(`POST.json not found next to main.ts: ${sourcePath}`);
}

const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outputDir, { recursive: true });

const outputPath = join(outputDir, "POST.json");
copyFileSync(sourcePath, outputPath);

console.log(`wrote POST.json to ${outputPath}`);
