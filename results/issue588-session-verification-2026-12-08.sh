#!/usr/bin/env bash
# #588 session verification: the focused owner contracts, lint and the small
# kernel rows at the branch head.  The full 189720-plane rows are not re-run
# here; the branch's src/ and tests/ are byte-identical to the tip they were
# measured at (results/issue588-full-rows-head8a7c5569-2026-12-07.log).
set -u
cd "$(dirname "$0")/.."

echo "# #588 session verification at $(git rev-parse HEAD) ($(date -u +%Y-%m-%dT%H:%M:%SZ))"
echo "# host $(nproc) cores; sage $(/sage/.venv/bin/python -c 'import sage.version; print(sage.version.version)')"
echo
echo "## the source is the measured bytes"
echo "\$ git diff --name-only 575c7b39..HEAD -- src tests"
git diff --name-only 575c7b39..HEAD -- src tests
echo
echo "## focused owner tests"
for file in \
  tests/lattices/test_a_cusp_names_its_plane_by_span.sage \
  tests/lattices/test_the_lift_registry_carries_the_finite_element.sage \
  tests/lattices/test_a_cusp_row_admits_its_orbits.sage \
  tests/lattices/test_a_proper_stabilizer_image_splits_the_divided_class_fibre.sage \
  tests/lattices/test_a_dropped_plane_is_collected.sage \
  tests/lattices/test_a_plane_transport_builds_one_span.sage
do
  echo "### $file"
  just test-file "$file" 2>&1 | grep -E '^(=+ .* (passed|failed)|FAILED|ERROR)' || true
  echo "exit=${PIPESTATUS[0]}"
done
echo
echo "## lint"
just test-lint tests/lattices/test_a_cusp_names_its_plane_by_span.sage 2>&1 | tail -1
echo
echo "## small kernel rows (the relation and the cusp identities)"
timeout 1800 /sage/.venv/bin/python tests/coble_gamma_co_2_incidence_rows.py \
  --lattice 'U+U(2)+<-2>' --rows Otilde,Otilde+ --route divided-class \
  --plane-class-index 0 2>&1 | grep -E 'decided:|audited|degree sequence|recorded counts'
echo "exit=${PIPESTATUS[0]}"
