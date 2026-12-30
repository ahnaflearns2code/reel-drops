#!/bin/bash
# q.sh EP NFRAMES WAITFOR : wait for previous, render halves in parallel, mux
cd /home/claude/b; E=$1; N=$2; W=$3
[ -n "$W" ] && while [ ! -f done$W ]; do sleep 3; done
cd e$E; H=$((N/2))
if [ ! -f a.mp4 ] && ! pgrep -f "e$E.*r.py p 0" >/dev/null && [ ! -f a.log -o "$E" != 20 ]; then
 python3 r.py p 0 $H a.mp4 > a.log 2>&1 & python3 r.py p $H $N b.mp4 > b.log 2>&1 & wait; fi
while [ ! -f a.mp4 -o ! -f b.mp4 ]; do sleep 3; done
printf "file a.mp4\nfile b.mp4\n" > l.txt; ffmpeg -v error -y -f concat -i l.txt -c copy v.mp4
ffmpeg -v error -y -i v.mp4 -i ../bed$E.wav -c:v copy -c:a aac -b:a 256k -shortest vs.mp4
touch ../done$E
