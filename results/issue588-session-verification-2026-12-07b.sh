#!/bin/bash
# Re-verification of #588 at the branch head, 2026-12-07 (second session of the day).
set -u
cd "$(dirname "$0")/.."
echo "# tree: $(git rev-parse HEAD) ($(git rev-parse --abbrev-ref HEAD))"
echo "# origin/itree/588: $(git rev-parse origin/itree/588)"
echo "# date: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo
echo "## src/ and tests/ against the measured full-row tip 575c7b39"
echo "git diff --name-only 575c7b39 HEAD -- src/ tests/"
git diff --name-only 575c7b39 HEAD -- src/ tests/
echo "[no paths above means byte-identical to the measured tip]"
echo
echo "## the release under test"
git diff main...HEAD -- src/sage_extensions/categories/orthogonal_quotients.py
echo
echo "## focused owner tests"
for f in \
  tests/lattices/test_a_cusp_names_its_plane_by_span.sage \
  tests/lattices/test_the_lift_registry_carries_the_finite_element.sage \
  tests/lattices/test_a_cusp_row_admits_its_orbits.sage \
  tests/lattices/test_a_dropped_plane_is_collected.sage \
  tests/lattices/test_a_plane_transport_builds_one_span.sage
do
  echo "=== just test-file $f"
  just test-file "$f" 2>&1 | tail -2
done
echo
echo "## lint"
just test-lint tests/lattices/test_a_cusp_names_its_plane_by_span.sage 2>&1 | tail -3
echo
echo "## small kernel rows: U + U(2) + <-2> (the #381 gate lattice)"
/sage/.venv/bin/python tests/coble_gamma_co_2_incidence_rows.py \
  --rows 'Otilde,Otilde+' --lattice 'U+U(2)+<-2>' --route divided-class \
  --plane-class-index 0 2>&1 | grep -E "decided:|audited|recorded counts" 
echo "exit=$?"
echo
echo "## small kernel rows: 6JRS = U + U + <-2> (plan.md's named lattice)"
echo "### the plan-named command without --plane-class-index (optional output on):"
/sage/.venv/bin/python tests/coble_gamma_co_2_incidence_rows.py \
  --rows 'Otilde,Otilde+' --lattice 6JRS --route auto 2>&1 | tail -4
echo
echo "### the same row with the optional plane-class-index output off:"
/sage/.venv/bin/python tests/coble_gamma_co_2_incidence_rows.py \
  --rows 'Otilde,Otilde+' --lattice 6JRS --route auto --plane-class-index 0 2>&1 \
  | grep -E "decided:|audited|agrees|recorded counts"
