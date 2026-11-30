# Submit checklist — post-x-nine-seconds-before-the-20261129-0600

## Bounty (checked 29 Nov 2026, 04:40 WIB)
- "Nine seconds before the deadline", $100, 50 places paid
  (1st $20, 2nd $11, 3rd $7, 4th $5, 5th $3, 6th–14th $2, 15th–50th $1)
- Opens: **2026-11-29T06:00:00Z = 13:00 WIB 29 Nov 2026**
- Deadline: **2026-12-01T06:00:00Z = 13:00 WIB 1 Dec 2026**
- 0 submissions when checked. Score = views + 10 × (likes + reposts +
  quotes + replies), read via FxTwitter after the deadline.
- Leaderboard reference: see LEADERBOARD-REFERENCE.md (this bounty empty;
  closest previous post-X bounty is Doppio poster; video pattern from
  STARFALL DODGE).

## ✅ Timing — this IS the post-opening revision session
- The bounty opened **2026-11-29T06:00:00Z = 13:00 WIB 29 Nov 2026**.
  This session (30 Nov 2026, 16:24 WIB) started AFTER the opening.
  The real revision was done here: official press-pack end card fetched,
  spliced over the last 2.5 s, code 7n7dapse typed in, video re-rendered
  and frames re-verified (see below). A bundle from this session is valid
  for the transcript window — but the bundle can only be made AFTER the
  post is live on X and the repo exists (both still pending, see below).
- Local git commit in this folder must be made in this session (not the
  pre-opening draft session).

## Ready now (verified locally, 30 Nov 2026 16:24 WIB)
- [x] `video.mp4` — 14 s, 720×1280, 30 fps, H.264, no audio, 492,260 bytes,
      sha256 `05e42857f3770358febd5c7c652e772f2a85dde1087c0135a015352110dca63f`.
      Frames checked at 0.5 / 2.5 / 5 / 7.5 / 9.5 / 10 / 11.5 / 13 / 13.9 s:
      hook "NINE SECONDS BEFORE THE DEADLINE", countdown 9→1 (9 at 2.5 s,
      6 at 5 s, 4 at 7.5 s, 2 at 9.5 s, 1 at 10 s — no skipped numbers),
      LOCKED at 11.5 s, official press-pack end card + code `7n7dapse`
      legible at 13 s and holding at 13.9 s. All legible.
- [x] Official press-pack end card — `press-pack/makefun-card-9x16-transparent.webm`
      (1080×1920, 60 fps, 2.5 s, transparent VP9), downloaded from
      https://make.fun/press/referral-card/9x16/makefun-card-9x16-transparent.webm,
      sha256 `286b76c671fa3bf3b1580a7c71675d7b7e502f4fb374b56d30f1104044808cd1`
      — verified byte-identical against https://make.fun/press/manifest.json.
      Used AS-IS per https://make.fun/press/llms.txt (laid over the last
      2.5 s, clip blurred sigma 28 + desaturated, code typed in JetBrains
      Mono Bold, ink #191419, at the manifest's exact field coordinates).
      Font + llms.txt + manifest.json saved in `press-pack/` for provenance.
- [x] `apply_end_card.sh` — the ffmpeg recipe (official llms.txt recipe,
      composite at 1080×1920/60fps, then scale to 720×1280/30fps).
      Re-runnable: `sh apply_end_card.sh`.
- [x] `render_video.py` + `render.sh` — PIL frames + ffmpeg, re-runnable.
      render_video.py docstring + end-card base updated to 7n7dapse
      (base frames are covered by the official card and never show).
- [x] `main.ts` — Node 22, stdlib only, copies POST.json to
      $MAKEFUN_OUTPUT_DIR. Two runs verified byte-identical (DETERMINISTIC-OK).
- [x] `POST.json` — DRAFT, post address empty (not posted yet).
- [x] `DRAFT-POST.txt` — exact required line included verbatim, plus
      play code **7n7dapse** and make.fun/r/7n7dapse.
- [x] `README.md` — badges now use owner karyawan-001; status updated
      (official end card in place, code 7n7dapse).
- [x] `LICENSE` (MIT), `LEADERBOARD-REFERENCE.md`.

## Still needed before submit — DO NOT submit yet
- [ ] **Nandita reviews the video** (`video.mp4`) and the draft post text.
- [ ] **Post on X** from **@Karyawan00r5** (confirmed by Nandita 30 Nov
      16:14 WIB — the account in her screenshot; NOT @SemutMsemut048).
      Post before 13:00 WIB 1 Dec, as a native video, with the text in
      DRAFT-POST.txt. Posting is done separately via Nandita's phone —
      the cloud browser is blocked by X (HTTP 403). Then fill in
      `POST.json` (post_url + post_id digits only) and re-run main.ts.
- [ ] **GitHub repo** — account karyawan-001 exists and is linked to
      make.fun. Parent creates the public repo via the browser (repo
      creation is the parent's job, not this session's), pushes this
      tree, and replaces nothing (badges already say karyawan-001).
- [ ] **Transcript bundle** — from THIS post-opening session (the one
      that replaced the end card, re-rendered and re-verified). Do NOT
      fabricate a bundle from the pre-opening draft session.
- [ ] Submit with the kit CLI (re-download kit if gone):
      `node cli/makefun.mjs submit --competition post-x-nine-seconds-before-the-20261129-0600 --repo-url https://github.com/<owner>/post-x-nine-seconds-before-the-20261129-0600 --commit <sha> --title "Nine seconds before the deadline" --bundle <bundle.tar.gz> --keypair ~/.makefun/makefun-keypair.json`
      Max 10 submissions/day, 20 total; last one before deadline counts.
- [ ] Keep the X post up and public until results are out; never buy/bot engagement.
