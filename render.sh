#!/bin/sh
set -e
cd "$(dirname "$0")"
ffmpeg -y -v error -framerate 30 -i frames/frame%03d.png -c:v libx264 -pix_fmt yuv420p -r 30 -movflags +faststart video.mp4
