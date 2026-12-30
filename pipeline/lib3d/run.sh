#!/bin/bash
# run.sh NN  -> builds b/NN
mkdir -p e$1; cp m.ttf e$1/; sed 's/bundle.js/bundle.js/' index.html > e$1/index.html
npx esbuild ep$1.js --bundle --outfile=e$1/bundle.js --log-level=error
sed "s#/home/claude/b'#/home/claude/b/e$1'#" r.py > e$1/r.py
