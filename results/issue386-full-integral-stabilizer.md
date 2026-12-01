# #386: the full integral stabilizer decides the plane split

## Result

`_plane_orbit_from_odd_stabilizer` now asks only
`exact_isotropic_stabilizer_generators` for the stabilizer data. It no longer discards
a two-coset answer merely because the plane has no parabolic-completeness
certificate. The marked-lattice fallback supplies the missing full-stabilizer proof,
so a second parabolic certificate would repeat the same obligation.

This is a per-ambient-orbit decision under D. Dutour Sikirić and K. Hulek,
arXiv:2302.01679v2, Lemma 3.6. It is not a lattice-wide exactly-two statement, a
determinant condition, or an assertion about an unreturned computation.

## Why the marked family is the full integral stabilizer

Let $P$ be a primitive totally isotropic plane of a nondegenerate integral lattice
$L$, let $N=P^\perp$ and $K=N/P$, and let $H=\operatorname{Stab}_{O(L)}(P)$.
The same argument applies to a marked isotropic flag with its allowed action on the
marking in place of $\operatorname{GL}(P)$.

1. Every $h\in H$ preserves $N$ and restricts to $\operatorname{Aut}(N)$. The
   parabolic decomposition of $\operatorname{Aut}(N)$ has the unipotent
   $\operatorname{Hom}(K,P)$ part, $O(K)$, and the allowed general-linear action on
   the marking. This is the decomposition used by the marked-lattice construction.
2. The construction extends generators of $\operatorname{Aut}(N)$ to rational
   isometries of $L\otimes\mathbb Q$ and includes the kernel fixing $N$ pointwise.
   Witt extension makes this group the full rational stabilizer $G$ of $N$. Thus it
   is not only an exhibited integral parabolic, and
   $H=G_L=\{g\in G:g(L)=L\}$.
3. The quotient-group construction supplies the full $O(K)$. In particular, the
   Eichler approximate generators alone are only a finite-index intermediate. The
   high-Witt branch also includes the full pointed stabilizer and transporters over
   the full orbit cover. If $A$ is the approximate subgroup, $v$ the base vector,
   $P_v$ its stabilizer, and $t_i$ transporters to the orbit representatives $r_i$,
   every element has the form $a t_i p$ with $a\in A$ and $p\in P_v$. Hence
   $O(K)=\langle A,P_v,t_i\rangle$, the generation argument of Dutour Sikirić--Hulek,
   Theorem 4.5. The low-Witt and definite branches use their own exact full-group
   constructions. There is no inference from a finite action on $P$ or $K$ to full
   integral generation.
4. `IntegralStructureAction` puts $G$ on the finite residue module $M/dM$. The
   selected lattice's orbit is identified with $G/G_L$. It realizes a transversal
   and every Schreier element $t_{s\cdot p}^{-1}s t_p$. Schreier's lemma says this
   complete family generates $G_L$, hence generates $H$. The later products and
   inverses only simplify the presentation and preserve the generated group.
5. Applying the joint character to this family therefore gives exactly $\chi(H)$.
   This proves the full-generation assertion throughout the marked construction's
   supported domain; an unsuccessful exact construction is not promoted to a
   certificate.

Consequently, a returned two-orbit answer on that domain has a containment proof
whether its family came from a certified parabolic or from the marked fallback.
The resident `len(splittings) > 1 and not certified` refusal was redundant and has
been removed. There is no remaining supported input whose containment is undecided
after `exact_isotropic_stabilizer_generators` returns. An unsupported or unfinished
computation emits no orbit count and is not relabelled as containment refusal.

## Public-path evidence

All runs used Sage 11.0.beta5 in `~/sage-image/run.sh`, with this clone bound at
`/repo`, `sys.path` ordered `/repo/src` then `/work/src`, and the read-only port
checkout bound at `/work`. The native workflow is run `87e6a1c7` on base
`352ebbc493afc235d94ac4317b55481fbe1e8a84`.

Before the source edit, the unchanged driver exercised three real public paths and
reported:

```
PASSED test_the_public_plane_orbit_call_returns_the_two_o_plus_orbits 31.375s
PASSED test_the_second_ambient_plane_class_is_a_single_o_plus_orbit 9.842s
PASSED test_the_marked_stabilizer_family_decides_a_plane_without_a_parabolic_certificate 5.064s
```

After the source edit, the same driver and unchanged assertions reported:

```
PASSED test_the_public_plane_orbit_call_returns_the_two_o_plus_orbits 30.462s
PASSED test_the_second_ambient_plane_class_is_a_single_o_plus_orbit 9.618s
PASSED test_the_marked_stabilizer_family_decides_a_plane_without_a_parabolic_certificate 4.901s
```

The remaining spinor and transport controls then reported:

```
PASSED test_o_plus_is_the_index_two_spinor_kernel 3.100s
PASSED test_the_plane_witness_is_an_odd_element_of_the_plane_stabilizer 0.947s
PASSED test_the_plane_count_under_o_plus_is_the_count_under_o 0.122s
PASSED test_nondiagonal_plane_levi_character 0.152s
PASSED test_the_exact_plane_stabilizer_family_survives_an_indefinite_quotient 0.823s
PASSED test_the_two_plane_classes_of_the_blind_lattice_are_three_o_plus_orbits 31.941s
```

These establish:

- two primitive representatives over the established split plane $P$, with ambient
  transports and no $O^+$ equivalence between the representatives;
- one orbit over the distinct ambient plane $Q$, proved by an integral stabilizer
  outside $O^+$; the separate $P$ and $Q$ classes still give $2+1$ orbits;
- one orbit on $U\oplus U\oplus U$, where the parabolic certificate is absent and
  the exact marked family contains outside-spinor elements;
- the indefinite-quotient fallback, exact real-spinor index-two behavior, and an
  odd determinant-one stabilizer. Real spinor is never replaced by determinant.

The repository's `qc_sage_session` collector also executed the deciding public test,
not only the driver:

```
.                                                                        [100%]
tests/lattices/test_oplus_plane_orbit_split.sage::test_the_public_plane_orbit_call_returns_the_two_o_plus_orbits: 31.83 s > 20 s
1 passed in 32.26s
```

The JUnit record has one test, no failure, error, or skip, with call time `31.833`
seconds. The image lacks `pytest-timeout` and `pytest-reportlog`, so this collector
run used `-o addopts=` together with the real `qc_sage_session`, suite-budget, and
test-lint plugins; test-lint enforcement was disabled for that behavioral run. The
default addopts run stopped at argument parsing and executed no test. Separately,
`test_lint` exited 1 at both base and head with the same eight findings; their only
changes are the six-line offset caused by the corrected module prose. This change
adds no lint finding and does not repair those pre-existing findings.

The logs are `issue386-full-stabilizer-before.log`,
`issue386-full-stabilizer-after.log`, `issue386-full-stabilizer-controls.log`,
`issue386-full-stabilizer-pytest.log`, `issue386-full-stabilizer-pytest.xml`,
`issue386-full-stabilizer-test-lint-baseline.log`, and
`issue386-full-stabilizer-test-lint.log` beside this note.

No behavioral red was manufactured. Every selected public input already returned
its mathematically correct answer before the edit. The defect was a redundant proof
requirement in the owner; the repair is the general full-stabilizer proof and the
unchanged public-path regression. Several larger experimental nonmaximal specimens
also returned outside stabilizers. Two larger searches exceeded their command cap
without returning a family; those caps are not evidence of undecidability and were
not used in the proof. No repository-wide suite was run.

Independent mathematical review remains required after delivery.
