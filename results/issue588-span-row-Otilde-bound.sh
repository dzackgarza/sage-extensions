#!/bin/bash
# The `Otilde` row's incremental allocation, sampled from outside the process.
#
# `cusps(2)` for `Otilde` takes the generic `_distinct_finite_ordered_set` route
# (the proved direct Coble section is `Otilde+`'s only), and that build is the
# dominant allocation of the whole row.  This samples the child's `VmHWM` so a
# bounded run still yields a real high-water mark rather than a wall-clock fact.
set -u
cd "$(dirname "$0")/.."
BOUND=${1:-1200}
LOG=results/issue588-span-row-Otilde-bound.log
: > "$LOG"
echo "# sampled VmHWM of results/issue588-span-row-cost.py --group Otilde" >> "$LOG"
echo "# bound ${BOUND}s; $(date -u +%Y-%m-%dT%H:%M:%SZ); tree $(git rev-parse --short HEAD)" >> "$LOG"
/sage/.venv/bin/python results/issue588-span-row-cost.py --group Otilde >> "$LOG" 2>&1 &
PID=$!
start=$(date +%s)
peak=0
while kill -0 "$PID" 2>/dev/null; do
  hwm=$(awk '/VmHWM/ {print $2}' "/proc/$PID/status" 2>/dev/null)
  if [ -n "${hwm:-}" ]; then
    mib=$((hwm / 1024))
    if [ "$mib" -gt "$peak" ]; then peak=$mib; fi
  fi
  now=$(date +%s)
  if [ $((now - start)) -ge "$BOUND" ]; then
    echo "# bound reached at $((now - start))s: VmHWM ${peak} MiB, the generic build had not returned" >> "$LOG"
    kill "$PID" 2>/dev/null
    wait "$PID" 2>/dev/null
    break
  fi
  sleep 15
done
wait "$PID" 2>/dev/null
echo "# final: VmHWM ${peak} MiB after $(( $(date +%s) - start ))s" >> "$LOG"
cat "$LOG"
