# One actual Coble kernel edge now returns its transporters (#381)

## Scope

This round repairs the first two library operations exposed by one explicit
primitive line–plane edge of `T_Co`, for both `Otilde` and `Otilde+`. It does
**not** claim that either full `569160`-edge `tits_building_incidence()` row
has returned. No full row and no divided-class/transporter-free proxy was run.
The base is `dc5d3acc3429467a7dca59d18a4992a2d3187c61`.

The test is `tests/lattices/test_the_coble_kernel_edge_has_its_transporters.sage`.
Its primitive plane is the established one, with basis

```
(0,1,1,-1,-1,-1,-1,-1,-1,-1,-1)
(2,0,0,-1,-1,-2,-2,-2,-2,-2,0)
```

and its line is the second basis vector. The product of the reflections in `h`
and `ep+fp` transports the flag and lies outside both kernel groups. For each
group the public calls must return `a` and `b`; then `b a^-1` must belong to the
group and transport the base line into the base plane. This directly checks
the public-witness unit without enumerating a cusp row.

## First failure: rank-two `DoubleCoset`

At the base, `Otilde.isotropic_equivalence_witness(moved_line, line)` returned
in 18.41 s. The corresponding plane call did not return in the 540 s cap. Its
repeated dumps were:

```
File ".../orthogonal_quotients.py", line 2751 in separates_witness_orbits
File ".../orthogonal_quotients.py", line 5174 in _subgroup_isotropic_equivalence_witness
```

Line 2751 evaluated `witness_image in libgap.DoubleCoset(...)` although the
left discriminant image was trivial. The committed test, run against the base
with a 45 s cap, exited `124`.

After replacing that double coset by the equal stabilizer subgroup when the
left image is trivial, the same probe returned the whole certificate:

```
[   15.49s    641.1MiB] Otilde: line transporter a returned in the group
[   31.62s    646.6MiB] Otilde: plane transporter b returned in the group
[   31.65s    646.6MiB] Otilde: b a^-1 lies in the group and carries the base line into the base plane
```

## Second failure: rebuilding a certificate already held

`Otilde+` then returned its line transporter but did not return its plane
transporter in a fresh 540 s probe:

```
[   16.59s    637.2MiB] Otilde+: line transporter a returned in the group
File ".../orthogonal_quotients.py", line 1980 in exact_isotropic_stabilizer_generators
File ".../orthogonal_quotients.py", line 5183 in _subgroup_isotropic_equivalence_witness
```

Line 1980 constructed the joint product's `RestrictedMapping`. Yet the
preceding separation call had already obtained `certified_parabolic_generators`
for this very plane, a generating family of its whole integral stabilizer.
Returning that family when present leaves every uncertified fallback intact.
The identical probe then returned:

```
[   15.94s    637.0MiB] Otilde+: line transporter a returned in the group
[   26.90s    637.0MiB] Otilde+: plane transporter b returned in the group
[   26.98s    637.0MiB] Otilde+: b a^-1 lies in the group and carries the base line into the base plane
```

## Checks run

The host is Sage 10.8, not the pinned Sage 11.0.beta5 image (that image is not
present in this container). The probes used actual library operations with
out-of-tree compatibility shims recorded in `.scratch/issue381/` plus
`pycddlib 3.0.2` and GAP Forms, installed only under that scratch directory.
The shims address Sage-version `free_module` rank calling, Gram parity,
immutable matrix subdivision and native `GF(2)` construction; they are not
committed. Therefore the pinned-image run remains to be done, and no stripped
arithmetic was substituted for a public operation.

The committed `.sage` tests themselves were loaded and each function called:

```
STABLE TEST PASS
stable test wall=26.09 rss=658604KiB

PLUS TEST PASS
plus test wall=28.18 rss=660280KiB
```

Other checks on the repaired tree:

```
1 files, 0 findings
ADJUSTER TESTS PASS                 (all 5 tests in test_the_adjuster_of_a_trivial_character_condition.sage)
SMALL INCIDENCE PASS                (both kernel incidences on U + U(2) + <-2>)
O PLANE PASS                        (full-O(T_Co) plane row)
O INCIDENCE PASS                    (full-O(T_Co) incidence)
```

The existing full-O/R evidence files were not edited. The R incidence was not
rerun: its recorded runtime exceeds this turn's ten-minute probe ceiling. The
full `Otilde` and `Otilde+` rows were deliberately not launched, so this commit
must not be read as closing the issue's original whole-row requirement.
