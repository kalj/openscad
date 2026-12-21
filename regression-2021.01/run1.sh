#!/bin/bash
# Usage: run1.sh <tag> <binary> <file.scad>
# Runs one model through one OpenSCAD binary and stores the log and geometry
# under out/<tag>/<path>.{log,stl,svg,rc}
tag=$1; bin=$2; f=$3
out=/tmp/claude-0/s/964346692848/scratchpad/reg/out/$tag/$f
mkdir -p "$(dirname "$out")"
dir=$(dirname "$f")
cd "/tmp/claude-0/s/964346692848/scratchpad/reg/corpus/$dir" || exit 0
base=$(basename "$f")
timeout 180 "$bin" -o "$out.stl" "$base" > "$out.log" 2>&1
rc=$?
if grep -q -i "Current top level object is not a 3D object\|Current top level object is not a 3D\|not a 3D object\|2D object" "$out.log"; then
  timeout 180 "$bin" -o "$out.svg" "$base" > "$out.log2" 2>&1
  rc2=$?
  echo "2d $rc2" > "$out.rc"
else
  echo "3d $rc" > "$out.rc"
fi
