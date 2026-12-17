#!/bin/bash
# How fast the runtime draws widgets, against how it was at another commit, and whether the pictures are the same.
#
#   bench.sh [-n runs] <base commit> [widget.owl]...     (every store widget and face without a list)
#
# Runs the working tree and the base in turn, offscreen, on copies: no source of a widget runs and nothing is
# written beside it. Times are medians over the runs, in ms, in Qt's own JavaScript engine, which is many times
# slower than node's. Widgets are without source data, so a layout that fills with it costs more than shown here.
#
# Needs quickshell, and python with Pillow for the pictures.

set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
repo=$(cd -- "$here/../../.." && pwd)
runs=3
[ "${1:-}" = -n ] && { runs=$2; shift 2; }
base=${1:?usage: bench.sh [-n runs] <base commit> [widget.owl]...}
shift
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT

mkdir "$out/new" "$out/base" "$out/files"
cp "$here"/../*.qml "$here"/../*.js "$out/new"
git -C "$repo" archive "$base" runtimes/quickshell | tar -x -C "$out/base" --strip-components=2 --exclude='*/test'
for d in new base; do
  cp "$here/bench/shell.qml" "$out/$d/shell.qml"
  # The same luck each run, and a count of the drawings.
  sed -i 's/Math\.random/benchRandom/g' "$out/$d/Owl.js"
  cat >>"$out/$d/Owl.js" <<'J'

var BENCH = { draws: 0, ms: 0 }
var benchSeed = 0
function benchRandom() { return (benchSeed = (benchSeed + 0.6180339887498949) % 1) }
var benchDraw = Instance.prototype.draw
Instance.prototype.draw = function(list, env, width, height) {
  var t = Date.now()
  try { return benchDraw.call(this, list, env, width, height) }
  finally { BENCH.draws++; BENCH.ms += Date.now() - t }
}
J
done

[ $# -gt 0 ] || set -- "$repo"/widgets/*/*/widget.owl "$repo"/faces/*/*/face.owl
BENCH_FILES=
for f; do
  to=$out/files/$(basename "$(dirname "$(realpath "$f")")")-$(basename "$f")
  while [ -e "$to" ]; do to=${to%.owl}_.owl; done
  cp "$f" "$to"
  BENCH_FILES+=$to$'\n'
done
export BENCH_FILES QT_QPA_PLATFORM=offscreen

for ((r = 0; r < runs; r++)); do
  for d in base new; do
    export BENCH_OUT=$out/$d-$r
    mkdir "$BENCH_OUT"
    quickshell -p "$out/$d" 2>&1 | sed -n 's/.*ROW \({.*}\).*/\1/p' >"$BENCH_OUT/rows"
  done
done
python3 "$here/bench/report.py" "$out" "$runs"
