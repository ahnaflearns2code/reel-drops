#!/bin/bash
cd /home/claude/reel-drops; E=$1; S=$2
cp ../b/e$E/vs.mp4 work/case-files-ep$E-$S-bed.mp4; mkdir -p pipeline/ep$E pipeline/lib3d
cp ../b/ep$E.js pipeline/ep$E/main.js; cp ../b/w$E.json ../b/s$E.py pipeline/ep$E/; cp ../b/{lib.js,mk.py,kit.js,r.py,sound.py,run.sh,q.sh,sheet.py,words.py,index.html} pipeline/lib3d/
git add -A; git commit -qm "Case Files #0$E: 3D reel source + bed video"; git -c push.negotiate=true push origin HEAD:main 2>&1 | tail -1
echo https://raw.githubusercontent.com/ahnaflearns2code/reel-drops/main/work/case-files-ep$E-$S-bed.mp4
