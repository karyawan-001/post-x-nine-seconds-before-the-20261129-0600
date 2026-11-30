#!/usr/bin/env python3
"""Render the draft video for post-x-nine-seconds-before-the-20261129-0600.
Creative decided in this session (draft, pre-opening — see SUBMIT-CHECKLIST.md):
- 14 s, 720x1280, 30 fps, 9:16 vertical, no audio.
- 0-2s hook (winner pattern: big hook in first 3 s): NINE SECONDS BEFORE THE DEADLINE, @makefunai
- 2-11s countdown 9..1, one number per second, entries landing, scoreboard settling, $100 / 50 places at stake
- 11-12s: LOCKED.
- 12-14s: base frames drawn as a plain end-card base; the OFFICIAL
  make.fun press-pack referral end card (9:16, transparent WebM from
  https://make.fun/press, sha256-verified) is laid over the last 2.5 s
  by apply_end_card.sh, with referral code 7n7dapse typed into its
  field in JetBrains Mono Bold. The base frames underneath are fully
  covered by the card's magenta wash and never show.
Frames are drawn with PIL, then assembled with ffmpeg (see render.sh).
Run apply_end_card.sh after this script to produce the final video.mp4.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 720, 1280
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frames")
os.makedirs(OUT, exist_ok=True)
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(size, bold=True):
    return ImageFont.truetype(BOLD if bold else REG, size)

def text_center(d, y, s, f, fill, w=W):
    bbox = d.textbbox((0, 0), s, font=f)
    tw = bbox[2] - bbox[0]
    d.text(((w - tw) // 2, y), s, font=f, fill=fill)

def bar(d, y, label, pct, color):
    d.text((60, y), label, font=font(28), fill=(255, 255, 255))
    d.rectangle([60, y + 44, 660, y + 64], fill=(40, 48, 80))
    d.rectangle([60, y + 44, 60 + int(600 * pct), y + 64], fill=color)

def scene(sec):
    img = Image.new("RGB", (W, H), (11, 16, 38))
    d = ImageDraw.Draw(img)
    # top strip
    d.rectangle([0, 0, W, 90], fill=(255, 193, 7))
    text_center(d, 22, "make.fun  •  @makefunai", font(34), (11, 16, 38))
    if sec < 2:
        text_center(d, 260, "NINE", font(190), (255, 255, 255))
        text_center(d, 470, "SECONDS", font(120), (255, 193, 7))
        text_center(d, 620, "BEFORE THE", font(56), (255, 255, 255))
        text_center(d, 690, "DEADLINE", font(56), (255, 255, 255))
        text_center(d, 900, "entries landing.", font(40, False), (180, 190, 220))
        text_center(d, 960, "leaderboard locking.", font(40, False), (180, 190, 220))
    elif sec < 11:
        n = 11 - sec  # sec 2 -> 9, ... sec 10 -> 1
        text_center(d, 200, str(n), font(320), (255, 193, 7))
        lines = {
            9: "ENTRIES LANDING",
            8: "SCOREBOARD SETTLING",
            7: "$100 AT STAKE",
            6: "50 PLACES PAID",
            5: "LAST ENTRY IS IN",
            4: "ALMOST LOCKED",
            3: "HOLD ON…",
            2: "TWO SECONDS LEFT",
            1: "LAST SECOND",
        }
        text_center(d, 620, lines.get(n, ""), font(48), (255, 255, 255))
        bar(d, 760, "1st", 0.92, (255, 193, 7))
        bar(d, 860, "2nd", 0.78, (120, 200, 255))
        bar(d, 960, "3rd", 0.64, (120, 255, 170))
        text_center(d, 1080, "the scoreboard settles", font(36, False), (180, 190, 220))
    elif sec < 12:
        text_center(d, 300, "LOCKED.", font(130), (255, 255, 255))
        text_center(d, 520, "the last entry", font(48, False), (180, 190, 220))
        text_center(d, 590, "is in.", font(48, False), (180, 190, 220))
        text_center(d, 760, "$100 at stake.", font(48), (255, 193, 7))
        text_center(d, 830, "50 places paid.", font(48), (255, 193, 7))
    else:
        # Base frames for the last 2 s — fully covered by the official
        # press-pack end card applied by apply_end_card.sh (never shown).
        img = Image.new("RGB", (W, H), (255, 255, 255))
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, W, 90], fill=(255, 193, 7))
        text_center(d, 22, "make.fun  •  @makefunai", font(30), (11, 16, 38))
        text_center(d, 240, "make.fun", font(130), (11, 16, 38))
        text_center(d, 420, "The next contest", font(52), (40, 48, 80))
        text_center(d, 490, "opens here.", font(52), (40, 48, 80))
        d.rectangle([110, 610, 610, 800], outline=(11, 16, 38), width=6)
        text_center(d, 630, "Play code:", font(36, False), (90, 90, 90))
        text_center(d, 685, "7n7dapse", font(60), (11, 16, 38))
        text_center(d, 830, "make.fun/r/7n7dapse", font(40), (11, 16, 38))
        text_center(d, 900, "@makefunai", font(40), (11, 16, 38))
    return img

for sec in range(14):
    im = scene(sec)
    for f in range(30):
        im.save(os.path.join(OUT, f"frame{sec*30+f:03d}.png"))
print("wrote 420 frames to", OUT)
