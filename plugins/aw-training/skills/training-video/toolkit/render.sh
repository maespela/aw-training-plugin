#!/bin/bash
# Voice, build, render and caption one or more videos.   Usage: ./render.sh v1 [v2 ...]
# Run from the project folder. Needs: python3 (numpy, faster-whisper), ffmpeg, node/npx, a Fish Audio key.
# Voiced runs in audio/<vid>_runs/ are reused as they are: delete a run's .wav to voice it again after a text change.
set -e
mkdir -p out
for v in "$@"; do
  echo "== $v: voice";    python3 voice_laura.py $v
  echo "== $v: segment";  python3 seg.py $v
  echo "== $v: clips";    python3 clips.py $v
  echo "== $v: build";    python3 build.py $v
  echo "== $v: mix";      python3 mix2.py $v
  echo "== $v: render";   rm -f out/${v}_raw.mp4
  npx -y hyperframes render comp_$v -o out/${v}_raw.mp4 -q looks
  echo "== $v: mux";      ffmpeg -v error -y -i out/${v}_raw.mp4 -i audio/${v}_narration.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out/${v}_final.mp4
  echo "== $v: captions"; python3 captions.py $v ${v}_final
  echo "== $v: done -> out/${v}_final.mp4"
done
