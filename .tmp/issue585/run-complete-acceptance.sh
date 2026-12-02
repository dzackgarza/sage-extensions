#!/bin/bash
set -euo pipefail
NAME=${1:?log name required}
ROOT=/workspace/nucleus/work/projects/p-8c69fc7199b5456b9cfab0b695f65a6c/repo
TREE=$ROOT/.scratch/issue585/repo
PORT=/workspace/nucleus/work/projects/p-165a6922b36b40789ddc90db34bb23c7/repo
LOG=$TREE/.tmp/issue585/$NAME.log
{
  echo "# tree: $(git -C "$TREE" rev-parse HEAD)"
  echo "# status: $(git -C "$TREE" status --porcelain | tr '\n' ' ')"
  echo "# load: $(cut -d' ' -f1-3 /proc/loadavg)"
  echo "# program: .tmp/issue585/probe-585-walk.py PROBE_PLANES=1000 PROBE_PHASE=check"
  echo "# inner process bound: 580 s; outer job bound: 600 s; reason: prior split 180.42--273.21 s and full invocations 273.8--359.1 s"
} > "$LOG"
cd /workspace/nucleus/work/home/sage-image
if HOME=/workspace/nucleus/work/home PEAKRSS_LABEL=$NAME PEAKRS_LIMIT_MIB=0 PROBE_PLANES=1000 PROBE_PHASE=check timeout -s KILL 580 python3 peakrss.py -- ./run.sh -w /repo \
  -b "$PORT:/work" \
  -b /workspace/nucleus/work/home/ai-review-ci:/ci \
  -b "$TREE:/repo" \
  -b "$ROOT/.scratch/issue585/home:/home/issue585" \
  -- /bin/sh -c 'export HOME=/home/issue585 PYTHONPATH=/ci/tool-artifacts/pytest_plugins:/repo/src:/work/src:/work PROBE_PLANES=1000 PROBE_PHASE=check; cd /repo; exec /sage/.venv/bin/python -u /repo/.tmp/issue585/probe-585-walk.py' >> "$LOG" 2>&1; then
  code=0
else
  code=$?
fi
echo "# launcher exit: $code" >> "$LOG"
exit "$code"
