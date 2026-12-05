# Public orbit operation: proof audit for issue 319

## Verdict, revision and scope

**All 349 comparison rows are covered by a mathematical proof of the actual
public operation at `39818b2b9713e250949a14f848f4fd2a4b94beb3`.**
No algorithmic defect was established in this audit. The numerical agreement
at `817427815139d70a7e35bec153ea581f7a6f219e` remains regression evidence;
it is not a premise of any proof below. The full matrix was not rerun.

The read-only `sage-indefinite-port` revision is
`991b88b095a42a1e3679569ea42328c900c120f6`. Spec Kit run `09427628` owns
this investigation. The shared host checkout and its active #381 work are
outside this contribution. No core operation or associated test was edited.

Two qualifications are necessary.

* This is a proof of the mathematical answers, not a guarantee of termination
  within a chosen time or memory bound. A separate `gamma-h-1` incidence probe
  was killed at its planned 1200-second limit after constructing the group and
  returned no incidence data. Its exit status was 137. It supplies no
  mathematical counterexample and was not retried.
* The pure-$\rho$ explanation in the generic divided-class plane docstring
  does not apply to $\widetilde O^+=\ker\rho\cap O^+$, because it does not
  contain $\ker\rho$. The actual Enriques row is nevertheless correct: the
  explicit spinor-negative, level-two stabilizers below prove that the stable
  and stable-positive partitions are identical. This is a documentation error,
  not a missing algorithmic theorem after that argument is supplied.

## Required clauses and primary sources

For every row we establish the following clauses.

1. The ambient $O(L)$ representatives are complete, with exact integral
   transports and no duplicates.
2. The requested subgroup's double cosets give its integral orbit splitting.
3. Every right stabilizer image comes from a full integral stabilizer, or from
   a proved lower/upper sandwich. A finite datum's stabilizer is not silently
   substituted for the integral stabilizer's image.
4. The objects are primitive throughout. Public subgroup stabilizers are
   genuine intersections, with complete generators. Incidence is exhaustive
   independently of the numerical `#I12` value.

The sources used with their exact scope are:

* **DSH:** Dutour Sikirić--Hulek, arXiv:2302.01679v2, Question 1.2,
  Question 2.1, Theorem 3.3, Theorem 3.5, Lemma 3.6, Sections 3.3--3.6 and
  4.1--4.3, and Theorems 4.5, 4.8, 4.9 and 4.10 with the flag extension that
  immediately follows Theorem 4.10. Lemma 3.6 is used only after quotienting
  by a normal subgroup contained in the left subgroup. It never supplies the
  ambient integral classification.
* **Allcock:** *The Period Lattice for Enriques Surfaces*,
  arXiv:math/9905166, Lemma 1 and Corollary 4. These prove two ambient
  primitive-isotropic vector orbits and two plane orbits on the Enriques
  lattice. They do not classify subgroup orbits or flags.
* **Scattone:** *On the compactification of moduli spaces for algebraic K3
  surfaces*, Proposition 5.4.7, Corollary 5.4.8(2), Theorem 4.0.1 and
  Sections 6.2--6.3. The proposition and corollary identify plane orbits with
  a definite genus. The closed #317 evidence establishes the mass-certified
  four- and nine-class enumerations used by the implementation. The memoir
  itself was not fetched again during this audit.
* **Nikulin:** *Integral symmetric bilinear forms and some of their
  applications*, Proposition 1.4.1, Theorem 1.14.2, Proposition 1.15.1 and
  Theorem 3.6.3. These supply overlattice gluing, the unimodular-complement
  correspondence and surjectivity of the quadratic discriminant
  representation in the stated even, indefinite, 2-elementary cases.
* **Conway--Sloane:** *Sphere Packings, Lattices and Groups*, Chapters 16
  and 27. These supply the Smith--Minkowski--Siegel mass formula and the
  Vinberg-chamber reduction used by the Scattone plane enumerator.
* **Mertens:** *Automorphism Groups of Hyperbolic Lattices*,
  arXiv:1303.3478v3, Algorithm 2.2, Theorem 2.1, Remark 3.2, Lemma 3.3,
  Proposition 3.8 and Theorem 3.15. These prove the connected perfect-domain
  tessellation, generation by cell stabilizers and side pairings, and
  finiteness of the quotient-cell traversal.
* **Seress:** *Permutation Group Algorithms*, Lemma 4.2.1, the Schreier
  generation theorem.
* **Gritsenko--Hulek--Sankaran:** *Abelianisation of orthogonal groups and
  the fundamental group of modular varieties*, Proposition 3.3(i) and the
  preceding equations. These put the Eichler transvections used below in the
  stable special-positive group and prove transitivity for equal square and
  divided class when two hyperbolic planes split off.
* **Zemel:** *The Structure of Integral Parabolic Subgroups of Orthogonal
  Groups*, Proposition 1.10. Its Levi formula gives the real spinor norm as
  the product of the plane-action determinant and the quotient spinor norm.
* **Research `19d91f9babd6f63232402752921420ef7059c974`:**
  `thm:enriques-spinor-orbit-agreement`, `thm:enriques-flag-witnesses` and
  `cor:enriques-preimage-vs-positive`. Explicit level-two,
  spinor-negative stabilizers at every line, plane and flag prove that a full
  discriminant preimage and its positive half have identical orbit
  partitions. This is not an algorithmic-completeness theorem.
* **Research `b636d06011b5a09cd67cb5e13e44dc70efea697d`:**
  `lem:congruence-stabilizer-preimage`, `lem:schreier-stabilizer` and
  `thm:schreier-discriminant-image`. These prove full integral stabilizer
  generation and its exact discriminant image from a finite residue action.

No Coble-specific monodromy or lifting theorem is used to discharge these
Enriques, Scattone, or Table 4 assumptions.

## The common exact orbit theorem

Let $G=O(L)$ and let $\chi$ be a finite character whose full preimage is the
requested subgroup $\Gamma=\chi^{-1}(S)$. For one ambient representative $x$,
put $H=\operatorname{Stab}_G(x)$. The $\Gamma$-orbits in $Gx$ are naturally
$\Gamma\backslash G/H$. DSH Lemma 3.6 applies with $U=\ker\chi\subseteq\Gamma$
and gives

$$
\Gamma\backslash G/H \;\simeq\;
S\backslash\chi(G)/\chi(H).
$$

The public loop implements precisely this at
`orthogonal_quotients.py:4969-5111`: it enumerates the ambient family and
transports one integral representative for each finite double coset.

### Exact right stabilizers

The marked-isotropic construction supplies the full rational parabolic group
by DSH Theorem 4.9. For a plane or flag, the DSH Theorem 4.10 induction and
its triangular-flag extension also supply exact equivalence and complete
ambient candidates.

Let $G_0$ be that rational group and $H_0=\{g\in G_0:gL=L\}$. The
`IntegralStructureAction` construction chooses a stable containing module $M$
with $dM\subseteq L\subseteq M$. The orbit of $L/dM$ in $M/dM$ identifies with
$G_0/H_0$. For its transversal $t_p$ and supplied letters $s$, Schreier's
lemma proves

$$
H_0=\left\langle t_{s.p}^{-1}st_p\right\rangle.
$$

These factors are integral self-isometries of $L$. Their discriminant images
are computed functorially through the actual integral orbit lattices. Hence
the returned character image is $\chi(H_0)$, not a lower bound or the
stabilizer of a discriminant-class surrogate. This is the content of research
`b636d060`'s `thm:schreier-discriminant-image`, implemented in
`rational_integral_stabilizers.py`.

The plane/flag shortcuts do not weaken this premise. A certified complete
parabolic may be used directly. Otherwise an exhibited family gives only a
lower bound $\chi(\langle F\rangle)\leq\chi(H)$. It is accepted only if its
image equals an upper bound containing $\chi(H)$; if that sandwich fails, the
code calls the full marked Schreier construction. A filtered parabolic
subfamily is never asserted to generate the integral flag stabilizer.

For the separate public subgroup stabilizer $B\cap\Gamma$, the code first
constructs the complete ambient marked stabilizer $B$ and then intersects.
Restricted-character Schreier generation uses the bound

$$
[B:B\cap\Gamma]\leq[G:\Gamma].
$$

It therefore generates the actual intersection, rather than filtering $B$'s
generators. Equal orbit partitions never replace this step.

### Primitive objects and transports

Every splitting lift is a word in integral isometries and is checked against
the character map. Transport by an isometry preserves integrality, primitivity,
rank and total isotropy. The primitive subobject and flag constructors check
these properties again, and the transport registry retains the actual source
and word. A finite class equality is never used as an integral transport.

## Incidence, independently of `#I12`

The incidence argument has no numerical-count premise.

1. **Flag projection.** Projection of a complete flag row gives exactly the
   incidence relation. Every edge comes from an actual flag. Conversely, an
   incident pair of cusp orbits has representatives forming a flag, whose
   class occurs in the complete flag row.
2. **Local double-coset cover.** Fix a plane $P$, put
   $\Pi=\operatorname{Stab}_G(P)$ and $K=\operatorname{Stab}_\Gamma(P)$, and
   let $H$ stabilize one seed line of $P$. The local orbits are
   $K\backslash\Pi/H$. If $R\leq H$, then
   $K\backslash\Pi/R\to K\backslash\Pi/H$ is surjective. Repetitions are
   allowed and are removed only after endpoint projection. DSH Lemma 3.6
   applies here to $\Pi\cap\ker\chi\trianglelefteq\Pi$, which is contained in
   $K$ by the full-preimage hypothesis.
3. **Ambient seeds.** If $F_0=(\ell_0<Q)$ is an ambient flag seed and $aQ=P$,
   then every $F=gF_0$ with plane $P$ satisfies $p=a^{-1}g\in\operatorname{Stab}(Q)$
   and $apa^{-1}\in\Pi$. Thus each ambient seed reaches its complete local
   $\Pi$-orbit. The union of all ambient seeds covers every line of $P$.
4. **Transported coverings.** Conjugation carries a covering between planes
   only when $\Gamma$ is normal in $G$. The code tests normality in the finite
   character image. Non-normal $\Gamma_h$ rows are recomputed per plane.
5. **Fallback and certificates.** Failure of a parabolic certificate invokes
   the complete flag-row fallback. Exact `None = non-equivalent` semantics are
   required when a seed's plane transport is sought. Every returned edge has
   actual $\Gamma$-transporters for both endpoints and a checked nesting.

Thus `tits_building_incidence` is exhaustive whenever the ambient sources,
complete local integral plane stabilizers, exact equivalence decisions and
cusp rows proved in the family sections are present. The acceptance driver
itself never calls this operation. Its `#I12` equality is not an incidence
proof, and one certificate per endpoint pair is not a flag-orbit count.

## Enriques rows: six on `029J` and two on `otilde-plus-t-en`

### Ambient classification

Allcock's Lemma 1 identifies the integral orthogonal group with that of the
odd unimodular model $I_{2,10}$, through an intrinsic real construction.
Saturated totally isotropic subspaces correspond to primitive integral
sublattices equivariantly. Corollary 4 consequently proves two line and two
plane classes. The supplied representatives are

$$
P_1=\langle e,e'\rangle,\qquad
P_2=\langle 2e+2f+w,e'\rangle,\qquad w^2=-8.
$$

They are separated by divisibility. The generic classifier is independently
covered by DSH Theorems 4.8--4.10 on this Witt-index-two lattice.

For flags, $P_1$ has two classes, separated by line divisibility. Level-two
shears are transitive within each. In $P_2$ the level-two shears preserve the
three parity classes, while the full plane stabilizer's divided-class action
joins them. Hence there are three ambient flag classes. The exact DSH flag
induction proves the same route algorithmically.

### The full group and $\Gamma_{\mathrm{En},2}$

The full-$O$ rows follow directly. The degree-two coinvariant construction is
Sterk's full preimage $\Gamma_{\mathrm{En},2}=\rho^{-1}(M)$; this group
identification does not use a Coble theorem. DSH's line and plane stabilizer
indices, with both distinct plane representatives present, establish the
finite class-fibre equalities. The common exact double-coset theorem then
proves its five line and nine plane classes algorithmically, rather than from
those published totals.

### $\widetilde O^+$

For the joint character $\chi=(\rho,\mathrm{sn})$, the common theorem already
applies. The special divided-class plane path computes the $\ker\rho$
partition instead. Its use is justified by the following objectwise theorem,
not by DSH Lemma 3.6 on $\rho$ alone.

Research `19d91f9` exhibits $\sigma_U$ and $\tau$ in
$\ker\rho\setminus O^+$ stabilizing the two base lines and planes. Since both
kernels are normal, ambient conjugates provide such a stabilizer at every
line and plane; the level-two shears and $\theta=E_1\tau$ provide one at every
flag. If $g$ carries $x$ to $y$ with negative spinor norm, multiplying it by
the witness at $x$ gives a positive transporter in the same group. Therefore
$\ker\rho$ and $\ker\rho\cap O^+$ have identical line, plane and flag
partitions. This proves both $\widetilde O^+$ rows and also the incidence
precondition, without asserting equality of stabilizers.

The separate `otilde-plus-t-en` tag constructs the same group and adds no new
hypothesis.

## Scattone rows: eight on `6JRX` and `6JRY`

Write

$$
\Lambda_{2k}=U^2\oplus E_8(-1)^2\oplus\langle-2k\rangle,\qquad k=1,2,
$$

and $D_k=E_8(-1)^2\oplus\langle-2k\rangle$.

### The $O^+$ and $\widetilde O^+$ line rows

The discriminant form of $\langle-2k\rangle$ has no nonzero isotropic class:
for $k=1$ its nonzero value is $-1/2\pmod{2\mathbb Z}$; for $k=2$ its nonzero
values are $-1/4$ or $-1\pmod{2\mathbb Z}$. Every primitive isotropic vector
therefore has divided class zero and divisibility one.

Because $\Lambda_{2k}$ contains $U^2$, Eichler's criterion applies. Its
transvections lie in $\widetilde O^+$, so they are transitive on these
vectors up to the sign accounted for by $-\mathrm{id}$. Hence the $O^+$ and
$\widetilde O^+$ line rows each have one class. This is a proof of attainment
and transitivity, not an inference from Scattone's numerical table.

### The ambient plane rows

Scattone's Proposition 5.4.7 and Corollary 5.4.8(2) give the equivariant
bijection $E\mapsto E^\perp/E$ from primitive isotropic plane orbits to the
genus of $D_k$. The implementation realizes each candidate as an actual
plane. Nikulin's Theorem 1.14.2 and Proposition 1.15.1 identify the genus
with primitive-vector orbits in the even unimodular complement. The Vinberg
chamber supplies a fundamental domain. The chamber enumeration has no
coordinate-box truncation: its norm walk is exhaustive, and it stops only
when the sum of reciprocal automorphism orders equals the independently
computed Smith--Minkowski--Siegel mass. Exact definite-isometry decisions
remove duplicate classes. This proves four classes for $k=1$ and nine for
$k=2$, and the mass certificate proves that no class is missing.

### The $O^+$ plane rows

A split-plane Levi factor contains $\operatorname{GL}_2(\mathbb Z)$. Choose
an element of determinant $-1$. It stabilizes the plane and has negative real
spinor norm; ambient conjugation supplies such an element in every plane
stabilizer. Thus an $O$-orbit cannot split under $O^+$: a negative transporter
can be multiplied on the right by that stabilizer. The four and nine ambient
classes therefore remain four and nine under $O^+$.

The public sign-only algorithm computes the same answer using the exact
integral plane stabilizer and DSH's finite double-coset construction. A failed
odd-witness search is not used as evidence of a two-orbit split.

## The 87 polarization families: 261 rows

For every card, the support decoder applies DSH Theorem 3.5's facet
convention: a barred entry lists the complement of the generating wall set,
an unbarred entry lists that set itself. The $g$-basis and its dual walls are
checked exactly, including the fundamental-chamber Table 3 anchors. The
resulting support vector is primitive. Conjugation preserves all three orbit
counts.

The coinvariant constructor computes the full vector stabilizer $O(M,h)$,
transports its discriminant image across the primitive glue and returns the
literal full preimage

$$
\Gamma_h=\rho_N^{-1}\!\left(\gamma\rho_M(O(M,h))\gamma^{-1}\right)
$$

of DSH equation (5). There is no generated approximation of this infinite
group, and $\ker\rho_N\subseteq\Gamma_h$.

Allcock supplies the ambient Enriques line and plane classes, and DSH
Theorems 4.8--4.10 with the flag extension prove their algorithmic ambient
counterparts. The common exact theorem then proves every line, plane and
flag split: complete integral stabilizers give $\rho_N(H)$, and the finite
double cosets provide exactly one actual transported representative per
$\Gamma_h$-orbit. The public subgroup/flag stabilizers are separately
completed by restricted-character Schreier intersection.

Finally, DSH's Tables 1--2 concern $\Gamma_h^+$, while the driver computes
$\Gamma_h$. Research `19d91f9` proves, with explicit level-two,
spinor-negative stabilizers of every line, plane and flag, that these two
groups have identical orbit partitions. Together with the independent
algorithmic proof above, this establishes all 261 rows for all 87 cards. It
is not inferred from matching numerical values.

## The 36 `#h` rows on `0128`

DSH Question 1.2 and Section 3.4 define the target as full $O(W)$-orbits of
primitive vectors of square $2d$ in $W=U\oplus E_8(-1)$. The driver calls
`vector_orbit_representatives(2d, content=1)`. This selects exactly the
primitive stratum; nonprimitive shells are not included. The card supplies
all 36 degrees $2,4,\ldots,72$.

DSH Theorem 4.8 is not applicable because $s(W)=1$. The actual route is the
Lorentzian perfect-cell algorithm.

1. Mertens's Algorithm 2.2 and Theorem 3.15 give a finite complete quotient
   of the connected perfect-domain tessellation. Exact configuration
   isometries decide cell equivalence, and every adjacency retains an
   integral side pairing. Theorem 2.1 gives generation by cell stabilizers
   and side pairings.
2. In one cell, barycentric-subdivision flags cover the cell modulo its
   stabilizer. A positive-square integral vector has intrinsic face-chain and
   coefficient data. Exact finite-group actions decide whether two vectors
   are locally equivalent.
3. In each selected simplicial cone, Smith residues enumerate every integral
   coset of the ray span. Nonnegative pairings bound every coefficient in
   the positive-square shell. These are proved bounds, not a height cutoff.
4. Local orbits are glued along facet side pairings. Connected components
   are therefore exactly the reduced-group vector orbits: every reduced-group
   word yields such a path, and one adjacency per facet orbit suffices by
   the local stabilizer action.
5. Negation exchanges the two time components, so every full $O(W)$-orbit
   meets the selected cone. If two selected vectors are equivalent, their
   transporter cannot leave that cone, hence they are already equivalent in
   the reduced group. Mertens's Remark 3.2 completes the passage to full
   $O(W)$.

Exact reduction isometries preserve square, content and equivalence. The
returned vectors are consequently a complete duplicate-free system of
primitive $O(W)$-orbits at every positive degree, which proves the primitive
coverage hypothesis required by the next family as well.

## The 36 `#Gamma_h` rows on `0128`

The same complete primitive representatives feed this row. The coordinate
isometry $D:W\to W(2)$ preserves content and doubles the square; the explicit
transport into the invariant lattice preserves both. Thus any omitted vector
orbit would be visible as an omitted finite-image conjugacy class. There is
none by the preceding proof.

For each primitive nonisotropic $h$, the complement $K=h^\perp\cap M$ is
negative definite. Write $M_0=\mathbb Zh\perp K$ and $H=M/M_0$. Nikulin's
Proposition 1.4.1 gives

$$
O(M,h)=\{\sigma\in O(K):(1\oplus\sigma)(H)=H\}.
$$

The implementation enumerates the full finite $O(K)$-orbit of the glue $H$
and forms all Schreier corrections. Seress's lemma proves that these generate
the full integral $O(M,h)$; no indefinite approximate group is involved.
Their images are exactly $\rho_M(O(M,h))$.

The coinvariant constructor then returns the full
$\Gamma_h=\rho_N^{-1}(S_h)$. Since $N$ is even, indefinite, nondegenerate and
2-elementary, Nikulin's Theorem 3.6.3 makes $\rho_N$ surjective, so
$\rho_N(\Gamma_h)=S_h$, DSH's barred finite group.

If $a(r)=h$ for an emitted representative $r$, functoriality gives conjugacy
of the finite images. Thus the complete primitive system makes the list of
finite images exhaustive up to conjugacy. The public subgroup-conjugation
G-set then uses the actual GAP `IsConjugate` relation to retain exactly one
representative of each class, not a numerical invariant. This proves all 36
rows.

## Row accounting and verification boundary

| Family | Rows | Proof |
| --- | ---: | --- |
| `029J` | 6 | Allcock, exact stabilizers, full preimage or spinor-witness partition |
| `otilde-plus-t-en` | 2 | The same stable-positive argument |
| Scattone `6JRX`/`6JRY` | 8 | Eichler lines, mass-certified ambient planes, odd-stabilizer $O^+$ planes |
| `gamma-h-1` through `gamma-h-87` | 261 | Exact full preimages, ambient induction, exact stabilizers and level-two partition equality |
| `0128` `#h` | 36 | Primitive content and complete Lorentzian perfect-cell classification |
| `0128` `#Gamma_h` | 36 | Complete primitive coverage, full glue-Schreier stabilizers and actual finite conjugacy |
| **Total** | **349** | **All clauses proved** |

The accepted CI enumeration supplies 349 distinct identifiers and 349 PASS
records at the comparison revision. This audit did not rerun it, and no new
Sage test suite was run because the contribution is a read-only proof
artifact. The single additional incidence probe timed out as recorded above
and is not cited as verification. The complete numerical run, the source
proof and the separate incidence argument play different roles; none is
replaced by another.

## Provenance reconciliation: R319-53e6c83d

The independent read-only review `R319-53e6c83d` returned **NO DEFECT
ESTABLISHED** for the scoped #319 proof and traced the principal claims to
actual public calls. It does not close #286. It does not certify
`tits_building_incidence_by_divided_classes`, and it assigns no evidential
weight to the timed-out probe.

The numerical run used `817427815139d70a7e35bec153ea581f7a6f219e`; the
mathematical audit used its descendant
`39818b2b9713e250949a14f848f4fd2a4b94beb3`. They are 127 commits apart, with
the comparison revision as the merge base. The scoped difference is 38
library files and `tests/enriques_polarization_rows_by_card.py`. The entire
change set was inspected against the public operations. No further numerical
run is required: each change either lies outside the comparison call graph,
preserves the mathematical contract, or replaces an unreliable shortcut by a
stronger exact certificate with the same target.

### Changes that directly touch the comparison

| File | Revision analysis |
| --- | --- |
| `tests/enriques_polarization_rows_by_card.py` | Documentation and citation formatting only. `_rows`, `_expected`, every lattice/group constructor, `_computed`, `_computed_table4_row`, `_orbit_count`, and all 349 expected values are unchanged. |
| `categories/group/predicate_subgroups.py` | Plane/incidence production is streamed while the same complete plane iterator, local covers and endpoint certificates are used. The other edits are presentation, caching, Coble-specific handling and formatting. `isotropic_orbit_representatives`, the full-preimage constructors and restricted-character stabilizer generation have the same contract. The alternate divided-class incidence edits are not used and are not certified by this acceptance. |
| `categories/orthogonal_quotients.py` | The direct Coble branch cannot run on any #319 row. The line/discriminant optimizations use the same exact finite images. The sign-only plane repair no longer treats a missing odd witness as proof of two orbits; it now computes double cosets against the full integral stabilizer. This is stronger, not a changed orbit definition. Streaming and registry changes do not change representatives or their transports. |
| `categories/isotropic_orbits.py` | The #386 sign-only stabilizer repair has the same target as the old public operation. The new odd-rank transitivity shortcut requires $|\det L|=d^{\operatorname{rank}L}$ with both signature indices at least two. It is false on the Scattone determinants and does not fire on any other #319 row. The named Enriques and chamber paths are unchanged. |
| `categories/isotropic_parabolics.py` | The four parabolic revisions replace the construction by a direct exact kernel/image assembly: the full radical block lattice, the complete trivial-quotient plane projection and lifts of the actual quotient image. The same integral block equations and the same integral stabilizer are computed. The change affects which certified family is supplied, not its group or the resulting double cosets. |
| `categories/lattice_morphisms.py` | The pinned source-reduction seed changes only which presentation/generator words are returned. The added reflection lifts are accepted only after proving equality with the upper bound. Definite-group basis reduction conjugates exact automorphisms and does not alter their group. The orbit and transport contracts are unchanged. |
| `categories/lattice_engines.py` | The deterministic reduction seed changes presentation only. Adding negation supplies the sheet-exchanging component that was missing from an edgewalk generating family; the ambient classifications independently prove that the old accepted counts are nevertheless correct. |
| `categories/lattices.py` | `div`, `primitive_dual` and `divided_discriminant_class` are refactored to share one Gram contraction. They still compute the nonnegative generator of $b(v,L)$ and then divide the same dual coordinates by it. There is no change to divided-discriminant data or to primitivity. |
| `categories/sets/finite_ordered_sets.py` | `admitted = tuple(points)` becomes lazy admission. The caller's pairwise-distinctness obligation, the points, ordinal cardinality and inverse equality lookup are unchanged. |
| `tensors/tensor.py` | Changes are comments and matrix-display subdivision control. Coset permutations and Witt-row arithmetic are unchanged. |

### The other 29 library files

| File | Why it cannot alter a #319 result |
| --- | --- |
| `all.py` | Loader prose and smooth-category exports only; no lattice operation or row name changes. |
| `categories/algebras/algebras.py` | Smooth/algebra provider construction outside the isotropic and finite-discriminant call graph. |
| `categories/functions/real_functions.py` | Smooth-function providers only. |
| `categories/functions/smooth_germs.py` | New smooth-germ implementation with no consumer in the comparison. |
| `categories/functors/linear_constructions.py` | Smooth dualization dispatch only. |
| `categories/group/g_sets.py` | Adds integer-translation orbit sets; finite subgroup-conjugation orbits continue to use the unchanged GAP `IsConjugate` relation. |
| `categories/group/groups.py` | Finite presentations, free-group maps and equalizers; it does not change subgroup conjugacy or orthogonal-group generation. |
| `categories/hyperbolic_lattices.py` | Adds edgewalk selectors and report presentation only. `fundamental_chamber()`, used by the Scattone certificate, is byte-identical. |
| `categories/isotropic_lifts.py` | Import normalization only. |
| `categories/manifolds.py` | Smooth-manifold implementation outside the comparison call graph. |
| `categories/modules/framed/finitely_generated/finitely_presented_modules.py` | Selected-presentation routing and cardinality decisions only. |
| `categories/modules/framed/framed_free_modules.py` | Representation and zero/one-generator cases; no lattice-orbit definitions. |
| `categories/modules/module_morphisms/module_morphisms.py` | Comment normalization and smooth affine composition; denominator and preimage formulas are unchanged. |
| `categories/modules/pure/modules.py` | Selected-presentation ownership only. |
| `categories/real_affine_spaces.py` | Smooth affine composition only. |
| `categories/rings/commutative_algebra.py` | Localization and smooth algebra outside the comparison. |
| `categories/rings/commutative_ideals.py` | Ideal operations outside the comparison. |
| `categories/rings/ring_foundation.py` | Exact-arithmetic and provider infrastructure; no pairing, quadratic-form or orbit formula changes. |
| `categories/sets/set_categories.py` | General set/family extensions; no predicate-subgroup definition, finite conjugacy relation or row-cardinality change. |
| `categories/vector_bundles.py` | Smooth bundle implementation outside the comparison. |
| `certificates/cobble_complete_plane_parabolic_generators.json` | Direct Coble section data only; no T_Co row is in #319. |
| `certificates/cobble_proper_plane_stabilizer_image.json` | Direct Coble proper-image data only. |
| `coble.py` | Coble direct-section construction only. #286's separate T_Co obligations remain outside this acceptance. |
| `language_runtime.py` | Formula-language additions for smooth functions, not the Python comparison driver or exact lattice arithmetic. |
| `logic.py` | Smooth exact-numeric comparison support only. |
| `owned_category.py` | Runtime/provider realization comments and host-cardinality selection; lattice and finite-orbit operations retain their explicit implementations. |
| `refine.py` | Provider comments and host-cardinality selection only; the row sets have explicit index sets and cardinality decisions. |
| `rings/complex.py` | Exact complex arithmetic outside the comparison. |
| `rings/real.py` | Comments and exact-approximation presentation only; spinor/orbit definitions are unchanged. |

### Acceptance after reconciliation

The known #386 shortcut is the only change that could affect an existing
mathematical answer: the old code treated a missing odd stabilizer witness as
a two-orbit proof. Scattone's four and nine plane results at the comparison
revision are independently valid because a split-plane Levi element of
determinant $-1$ has negative real spinor norm by Zemel's Proposition 1.10,
and ambient conjugation provides such a stabilizer at every plane. The later
repair requires a complete stabilizer for any two-orbit answer and therefore
strengthens the proof without changing those results.

The comparison revision, the proof revision and the independent verdict are
therefore consistent with the original #319 acceptance. The exact audited
implementation revision remains
`39818b2b9713e250949a14f848f4fd2a4b94beb3`; the initial proof artifact is
`53e6c83d6d31032e32a5063fb5c70aca24e54924`, and this reconciliation is an
additional documentation-only commit. #286 remains open with its own T_Co
object, group, per-class stabilizer-index and incidence obligations. The
alternate divided-class incidence operation is explicitly excluded from this
acceptance.
