r"""Check exact ranking and rejection of a duplicated real incidence edge."""

import json

from sage_extensions.all import *
from coble_gamma_co_2_incidence_rows import RowStatus, row_contract


lattice = Lattices(ZZ)("U") + Lattices(ZZ)([[0, 2], [2, 0]]) + Lattices(ZZ)([[-2]])
subgroup = lattice.stable_orthogonal_group()
relation = subgroup.tits_building_incidence_by_divided_classes()
incidences = tuple(relation)
lines = tuple(subgroup.cusps(1))
planes = tuple({id(incidence.plane_cusp()): incidence.plane_cusp() for incidence in incidences}.values())
first = next(iter(relation))
assert relation.ranking_map()(first) == 0
assert relation.ranking_map().inverse()(0) is first
outcome = row_contract(lattice, subgroup, "duplicate-check", lines, planes, incidences + (incidences[0],), "divided-class")
assert outcome.status is RowStatus.CONTRACT_VIOLATION
assert outcome.status.exit_status == 2
print(json.dumps({"duplicate_status": outcome.status.name, "exit_status": outcome.status.exit_status, "unique_edges_before_duplication": len(incidences)}), flush=True)
