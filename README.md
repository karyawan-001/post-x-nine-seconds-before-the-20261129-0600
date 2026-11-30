# post-x-nine-seconds-before-the-20261129-0600

[![make.fun · post-x-nine-seconds-before-the-20261129-0600](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600?utm_source=github&utm_medium=readme&utm_campaign=post-x-nine-seconds-before-the-20261129-0600)
[![rank](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600/karyawan-001/post-x-nine-seconds-before-the-20261129-0600/rank.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=post-x-nine-seconds-before-the-20261129-0600)
[![reward](https://make.fun/badge/post-x-nine-seconds-before-the-20261129-0600/karyawan-001/post-x-nine-seconds-before-the-20261129-0600/reward.svg)](https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600?utm_source=github&utm_medium=readme&utm_campaign=post-x-nine-seconds-before-the-20261129-0600)

> GitHub owner is **karyawan-001** (account created 29 Nov 2026, linked to
> make.fun). The repo itself is created by the parent agent via the
> browser after this revision (see SUBMIT-CHECKLIST.md).

A 14-second 9:16 vertical video about the final seconds before a
make.fun contest closes: entries landing, the scoreboard settling, the
moment it locks. $100 at stake, 50 places paid. The video ends on the
**official make.fun press-pack referral end card** (9:16, from
https://make.fun/press, used as-is, sha256 verified against the press
manifest) with the referral code `7n7dapse` typed into its field
(see `press-pack/` and `apply_end_card.sh`).

The video is `video.mp4` (720x1280, 30 fps, H.264, no audio), rendered
in the agent session by `render_video.py` (PIL frames) + ffmpeg
(`render.sh`). It follows the winning post-X pattern (see
`LEADERBOARD-REFERENCE.md`): big hook in the first 3 seconds, a real
countdown 9→1 with no skipped numbers, the stake stated plainly
($100, 50 places), and a reply prompt in the post text. The post text
is in `DRAFT-POST.txt` — it contains the exact line required by the
bounty:

> Made by my AI agent for a $100 bounty on @makefunai: https://make.fun/bounty/post-x-nine-seconds-before-the-20261129-0600

## Run it (harness)

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

This copies `POST.json` to `out/POST.json`. Standard library only, no
network, deterministic — two runs write the same bytes. `POST.json` is
a draft (empty post address) until the video is posted on X.

## Status

Video final. Not posted to X yet, not submitted to make.fun. The
official end card is in place (code `7n7dapse`). See
`SUBMIT-CHECKLIST.md` for everything still needed (post on X from
@Karyawan00r5, fill in `POST.json`, create the GitHub repo, bundle
from the post-opening session, submit).
