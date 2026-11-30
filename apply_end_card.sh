#!/bin/sh
# Apply the OFFICIAL make.fun press-pack referral end card (9:16) over the
# last 2.5 s of video.mp4, with referral code 7n7dapse typed in its field.
# Recipe: https://make.fun/press/llms.txt ("Putting the card on a video"),
# numbers from https://make.fun/press/manifest.json referral_card.fields "9:16".
# The card file is used AS-IS (sha256 verified against the manifest);
# only the code is typed in, in JetBrains Mono Bold, ink #191419.
# Output: video.mp4, 14 s, 720x1280, 30 fps, H.264, no audio.
# The base clip is 720x1280, so the composite runs at the card's native
# 1080x1920/60fps (exact official coordinates), then scales to 720x1280/30fps.
set -e
cd "$(dirname "$0")"
CLIP=video.mp4
CODE=7n7dapse
FONT=press-pack/JetBrainsMono-Bold.ttf
CARD=press-pack/makefun-card-9x16-transparent.webm
W=1080 H=1920 LEN=2.5 REST=1.433 CX=210 CY=1232 CW=5 CH=78 MID=1271 SIZE=62
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$CLIP")
T=$(awk "BEGIN{print $D-$LEN}")
R=$(awk "BEGIN{print $T+$REST}")
echo "clip duration: ${D}s, card starts at: ${T}s, code appears at: ${R}s"
ffmpeg -y -i "$CLIP" -c:v libvpx-vp9 -i "$CARD" -filter_complex "
[0:v]scale=$W:$H:force_original_aspect_ratio=increase,crop=$W:$H,setsar=1,fps=60,format=yuva420p,split[clip][soft];
[soft]gblur=sigma=28,eq=saturation=0.35,fade=t=in:st=$T:d=0.8:alpha=1[soft];
[clip][soft]overlay[bg];
[1:v]format=yuva420p,setpts=PTS-STARTPTS+$T/TB[card];
[bg][card]overlay=eof_action=pass,
drawbox=x=$CX-2:y=$CY-2:w=$CW+4:h=$CH+4:color=white:t=fill:enable='gte(t,$R)',
drawtext=fontfile=$FONT:text=$CODE:fontsize=$SIZE:fontcolor=0x191419:x=$CX:y=$MID-(ascent-descent)/2:enable='gte(t,$R)',
scale=720:1280,fps=30[vout]" \
  -map '[vout]' -an -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart video-final.mp4
mv video-final.mp4 video.mp4
echo "done: video.mp4"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate -show_entries format=duration,size -of default=noprint_wrappers=1 video.mp4
sha256sum video.mp4
