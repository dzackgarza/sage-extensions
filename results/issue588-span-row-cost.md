# The plane row's own cost, separated from the whole run's peak (#588)

`#588`'s third acceptance bullet bounds the **whole** plane row: 189 720 cusps
whose peaks must stand under 2.5 GiB. `results/issue588-kernel-incidence-acceptance.py`
measures exactly that, and its green logs record 1949.82 MiB (`Otilde`) and
2133.20 MiB (`Otilde+`) with every representative built, validated and dropped.

The specification audit's **SE-588-PERF-01** asks for one thing more than that
total: *"distinguish total peak from incremental row allocation"*. A whole-run
peak also carries the Sage process, the lattice, the subgroup and the split's
coset tables, so it cannot by itself say what the row costs — and the headline
number `#588` exists to remove, **12.29 GiB**, is the cost of the row itself
(69 570 B and 5.98 ms per plane, one constructed subobject each).

`results/issue588-span-row-cost.py` measures the row and nothing else: it builds
the lattice and the subgroup, reads `VmHWM`, then builds `subgroup.cusps(2)` and
reads `VmHWM` again. No `representative()` is called, so no plane is
constructed — the row's cost is the spans, the registered finite elements and
the cusp objects, which is what `#588` replaces the subobjects with.

## Measured (2026-12-07, this branch, `/sage/.venv/bin/python`, 4 CPU, 15 GiB)

`VmHWM` is the process high-water mark and GAP is loaded as `libgap` in this
process, so the reading covers the engine too.

| group | baseline | after `cusps(2)` | row increment | bytes per cusp | per-cusp time |
| --- | ---: | ---: | ---: | ---: | ---: |
| `Otilde+` (`stable_positive_orthogonal_group`) | 304.06 MiB | 465.77 MiB | **161.70 MiB** | **893.7 B** | 0.082 ms |
| `Otilde` (`stable_orthogonal_group`) | 301.73 MiB | _pending_ | _pending_ | _pending_ | _pending_ |

Two runs of the `Otilde+` probe agree: 161.80 MiB / 894.2 B per cusp in the
first, 161.70 MiB / 893.7 B per cusp in the second.

Against the removed cost of 69 570 B per plane, the retained row is **77.8x**
smaller per plane: 189 720 planes cost 161.70 MiB instead of 12.29 GiB.

## Why the two groups take different routes

`cusps(2)` takes the proved direct Coble section
(`_coble_direct_plane_cusps`, the finite transports and eight star seeds of
`#390`) **only** for `lattice.stable_positive_orthogonal_group()`. Any other
subgroup — including `stable_orthogonal_group()`, which is `Otilde`, not
`Otilde+` — falls through to the generic
`_distinct_finite_ordered_set(... _yield_subgroup_isotropic_orbit_representatives ...)`
build. The probe takes exactly the routes the public call takes; it does not
special-case, so the two columns are two different public routes, not two
timings of one.

This is also why the full acceptance's `Otilde` run reaches its row through
`tits_building_incidence_by_divided_classes()` first: that call builds and
caches the plane row, so the audit loop's `subgroup.cusps(2)` is already
answered when it asks.

## Files

- `results/issue588-span-row-cost.py` — the probe.
- `results/issue588-span-row-Otilde-plus.log` — the direct section's row.
- `results/issue588-span-row-Otilde.log` — the generic build's row.
