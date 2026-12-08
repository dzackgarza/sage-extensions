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

## Measured (2026-12-07 and 2026-12-08, this branch, `/sage/.venv/bin/python`, 4 CPU)

`VmHWM` is the process high-water mark and GAP is loaded as `libgap` in this
process, so the reading covers the engine too.

| group | route `cusps(2)` takes | baseline | after the row | row increment | bytes per cusp | per-cusp time |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| `Otilde+` (`stable_positive_orthogonal_group`) | proved direct Coble section, **lazy** | 305.54 MiB | 467.38 MiB | **161.84 MiB** | **894.5 B** | 0.056 ms |
| `Otilde` (`stable_orthogonal_group`) | generic orbit row, **materialized** | 297.75 MiB | 2157.57 MiB | **1859.82 MiB** | **10279 B** | 17.48 ms |

Both groups were measured; neither cell is an extrapolation. `Otilde+` was read
three times — 161.80 MiB / 894.2 B (first), 161.70 MiB / 893.7 B (second,
`results/issue588-span-row-Otilde-plus.log`) and 161.84 MiB / 894.5 B (third,
`results/issue588-span-row-Otilde-plus-head.log`) — and `Otilde` once,
(`results/issue588-span-row-Otilde.log`), whose four events are the baseline,
the row, the 189 720 distinct spans and `"acceptance": "complete"`. Earlier
`Otilde` attempts were cut off by this container and are kept as attempts in
`results/issue588-span-row-Otilde-bound.log`; the completed reading supersedes
them.

Against the removed cost of 69 570 B and 5.98 ms per plane:

| group | per plane before | per plane after | factor |
| --- | ---: | ---: | ---: |
| `Otilde+` | 69 570 B | 894.5 B | **77.8x** |
| `Otilde` | 69 570 B | 10 279 B | **6.8x** |

So 189 720 planes cost 161.84 MiB on the direct section and 1.82 GiB on the
generic row, instead of 12.29 GiB in both cases. The generic row is the larger
of the two because it is a *materialized* row of 189 720 cusp objects, one Sage
parent a plane, while the direct section's row is lazy — it retains the split
and the finite transports, not the cusps — and builds each cusp only while a
reader walks it.

Both readings sit under the 2560 MiB bound, and `Otilde`'s is what the whole-row
acceptance's own peak records: its 1949.82 MiB is already the mark at audit
position 10000, with 179 720 representatives still to build, so the whole run's
peak is the row build's peak and not the representatives'. The probe's 2157.57
MiB and that run's 1949.82 MiB are two independent readings of the same row on
the same source, 10% apart on allocator behaviour; neither is extrapolated, and
neither is above the bound.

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
answered when it asks — its row calls return at 2084.5 s and the first
representative audit event is at 2187.8 s.

That the generic build, and not the representatives, is `Otilde`'s allocation
is visible in the acceptance log itself: the 1949.82 MiB peak is already the
`high_water_mib` of the *first* audit event, position 10000, before 179720 of
the 189720 representatives have been built at all. The whole row's peak is the
row build's peak.

`results/issue588-span-row-Otilde-bound.sh` samples that build from outside the
process, so a bounded run still reports the child's `VmHWM`:

```
$ bash results/issue588-span-row-Otilde-bound.sh 1500
```

Every attempt in this container was cut off before the bound (see above), so the
log `results/issue588-span-row-Otilde-bound.log` holds only the header and the
baseline line; it is kept as the record of the attempt, not as a reading.

## Files

- `results/issue588-span-row-cost.py` — the probe.
- `results/issue588-span-row-Otilde-plus.log` — the direct section's row.
- `results/issue588-span-row-Otilde.log` — the generic build's row.
