// post-x-nine-seconds-before-the-20261129-0600
// Node 22, standard library only, no network.
// Harness (program/v1): copy POST.json to $MAKEFUN_OUTPUT_DIR, so two runs
// write byte-identical output. The video itself (video.mp4) is rendered by
// render_video.py + ffmpeg in the agent session that made it (see
// SUBMIT-CHECKLIST.md); this program does NOT re-render the video, it only
// hands in the post address. POST.json is a draft until the post exists:
// its address fields are empty strings until Nandita posts the video on X
// at or after the opening (2026-11-29T06:00:00Z = 13:00 WIB 29 Nov 2026).
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const root = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? join(root, "out");
mkdirSync(outDir, { recursive: true });
const post = readFileSync(join(root, "POST.json"), "utf8");
writeFileSync(join(outDir, "POST.json"), post);
console.log("wrote POST.json to", outDir);
