# The stabilizer of the blind plane is inside the spinor kernel: two `O⁺`-orbits, proved (#386)

The plane `P = <e1, e2>` of the even lattice with Gram
`G = [[0,0,3,0],[0,0,0,9],[3,0,-6,-5],[0,9,-5,-6]]` has `chi(Stab_G(P)) = {1}` for the
real spinor norm `chi`, and therefore, by D. Dutour Sikirić and H. Hulek,
arXiv:2302.01679v2, Lemma 3.6, p. 22, the `O(L)`-orbit of `P` is **exactly two**
`O⁺(L)`-orbits. This is the containment proof the plane was missing; it is not a
count obtained from a failed witness search.

Everything below is exact arithmetic; the identities were checked with `sympy` over
`Q` and the congruences with Python integers, in the transcript at the end.

## 1. Block form and the two isometry equations

`G` is `[[0, C], [C, B]]` with `C = diag(3, 9)` and `B = [[-6, -5], [-5, -6]]` in the
splitting of the basis into `(e1, e2)` and `(e3, e4)`. A `g` with `g(P) = P` is
`[[A, S], [0, D]]` with `A, D` in `GL_2(Z)` and `S` integral, and `g^T G g = G`
is the two equations

  (i)  `A^T C D = C`,
  (ii) `D^T C S + S^T C D + D^T B D = B`

(the `(1,1)` block of `g^T G g` vanishes because the `(1,1)` block of `G` does, so no
`S^T C S` term appears; the `(2,1)` block is the transpose of `(1,2)`). From (i),
`det A · det D = 1`.

## 2. Every integral element of the stabilizer has ``det A = 1``

Write `A = [[a, b], [c, d]]` and `Delta = ad - bc = ±1`. Solving (i),

  `D = C^{-1} A^{-T} C = (1/Delta) [[d, -3c], [-b/3, a]]`,

so `D` integral forces `3 | b`; put `b = 3 beta`. Then `D^T C = C A^{-1}`, so (ii)
reads `P S + (P S)^T = N` with `P = C A^{-1}` and `N = B - D^T B D`. Its `(1,2)`
entry on the left is

  `3 (3 a r - b s - 3 c p + d q) / Delta`   for `S = [[p, q], [r, s]]`,

which is an integer multiple of `3`, and on the right is

  `N_{12} = -5 - 2ab + 5ad + 5bc - 18cd`,

which is the expansion of `-5a²d² + 10abcd - 2ab + 5ad - 5b²c² + 5bc - 18cd`
after `Delta² = 1` (i.e. `a²d² + b²c² = 1 + 2abcd`). Reducing mod `3` with `b = 3 beta`,
all but two terms vanish and the equation reads `1 + 2ad = 0 (mod 3)`, i.e.
`ad = 1 (mod 3)`. Hence

  `Delta = ad - bc = ad - 3 beta c = ad = 1 (mod 3)`,  and  `Delta = ±1`,  so `Delta = 1`.

So the stabilizer meets only the `det A = +1` part of the real parabolic. In
particular `det g = det A · det D = 1` for every integral `g` fixing `P` setwise, which
is why no determinant can witness anything on this plane: the seven odd-determinant
plane actions of `plane_odd_character_witness` cannot lift here at all.

## 3. `chi = 1` on the real block group with ``det A = 1``

Let `G^+ = {g in O(V) : g(P) = P, det A = 1}`.

* `G^+` is connected. `A` ranges over `GL_2^+(R)`, which is connected; `D = C^{-1} A^{-T} C`
  is continuous in `A`; and the solutions `S` of (ii) are an affine space, because
  `E ↦ C E + E^T C` is onto the symmetric matrices with a one-dimensional kernel.
  So `G^+` is a fibre bundle over a connected base with connected fibres, and `1` lies
  in it.
* `chi` is trivial on `G^+`. The real spinor norm restricted to a chart of the
  Cartan–Dieudonné decomposition is a polynomial function of the reflecting vectors,
  so `chi: O(V) -> {±1}` is a continuous homomorphism; a continuous homomorphism into
  a discrete group is trivial on the identity component, and `G^+ ⊆ O(V)^0`.

By section 2 every integral `g` in `Stab(P)` lies in `G^+`. Hence `chi(g) = 1` for all
of them: `chi(Stab(P)) = {1}`, the containment, and two `O⁺`-orbits by the lemma.

## 4. Sharpness: the containment is an integrality statement

The real stabilizer is *not* inside `O^+`:

  `g1 = [[1, 0, 0, 0], [0, -1, 10/9, 0], [0, 0, 1, 0], [0, 0, 0, -1]]`

satisfies `g1^T G g1 = G` (verified entry by entry) and fixes `P` setwise, with
`A = D = diag(1, -1)` and `det A = -1`. It is the product `s_{w1} s_{w2}` of the
reflections in `w1 = (0, 2, 0, 3)` and `w2 = (0, 0, 0, -3)`, with `b(w1,w1) = 54` and
`b(w2,w2) = -54`, so `chi(g1) = -1`. So `chi = sign(det A)` on the real stabilizer, and
section 2 says the lattice kills exactly the negative half.

## 5. What was run, and what was not

Run here (this VM, plain `python3` + `sympy`), all exact:

* `LHS(1,2) = 3(3ar - bs - 3cp + dq)/Delta` — identity verified symbolically.
* `D = (1/Delta)[[d, -3c], [-b/3, a]]` — verified symbolically.
* `N_{12}` reduces to `-5 - 2ab + 5ad + 5bc - 18cd`, and to `1 + 2ad` mod `3` — verified.
* `g1^T G g1 = G`, `q(w1) = 54`, `q(w2) = -54`, `s_{w1} s_{w2} = g1` — verified.
* Ten integral stabilizer elements with `|A| <= 6` (the congruence of section 2 is
  consistent with them: all have `det A = 1`) and the named unipotent candidates, each
  with real spinor norm `+1` by an explicit Cartan–Dieudonné decomposition; that
  decomposition was calibrated on products of two reflections, where `chi` must be
  `sign(b(v,v) b(w,w))`. This is a cross-check, not the proof: the proof of section 3
  needs no decomposition.

**Not run here: the library.** On this host `sage_extensions` cannot be imported, so
the public call and its count were not measured *in this container*:

```
$ /opt/math/bin/sage -c "import sys; sys.path.insert(0,'.scratch/m386/src'); from sage_extensions.all import *"
  File ".../src/sage_extensions/all.py", line 18, in <module>
    import sageparse.preparser.research
ModuleNotFoundError: No module named 'sageparse'

$ /opt/math/bin/sage -c "... from sage_extensions.categories.lattices import Lattices"
  File ".../src/sage_extensions/rings/real.py", line 1322, in <module>
    RR = ExactRealField()
  File ".../src/sage_extensions/categories/modules/native_modules.py", line 227, in construct
    free = self.base_ring().free_module(1)
  File ".../sage/categories/rings.py", line 1710, in free_module
    raise ValueError("base must be a subring of this ring")
ValueError: base must be a subring of this ring
```

`/opt/math/bin/sage` is Sage 10.8; the library targets 11.0.beta5, whose
`Ring.free_module` accepts the rank argument used at `native_modules.py:227`. This is
**implementation cost of the environment, not mathematical undecidability**: the
statement of section 2 is exact integer arithmetic, and the count follows from it and
the lemma. The pinned image (`~/sage-image/run.sh`) does not exist in this container.

## 6. Where the count stands, and why it is not a refusal

The containment has an executable form, and it is already on `main`:
`tests/lattices/test_oplus_plane_orbit_split.sage`, fifth test, asks the plane's
certified family of `O^+` — fifteen generators, every one of them inside, 0.9 s. So
`chi(Stab(P)) = {1}` is measured as well as proved, and by arXiv:2302.01679v2, Lemma
3.6, p. 22 the `O(L)`-orbit of `P` is exactly two `O^+`-orbits.

The plane **row number** is still unmeasured, and the reason is the public call's cost,
not the mathematics: `isotropic_orbit_representatives(2)` did not return inside ten
minutes on the host where the family above was measured. That is the trap
`plane_odd_character_witness`'s own docstring names — a route that lists
`chi(Gamma)` element by element builds one live lift per element of an ambient image
of order about `4.7·10^13`. The certified branch does not need that image: its
right-hand group is the plane's stabilizer image, which section 2 shows is trivial. A
row that ranges over the ambient image here is paying for a datum the containment has
already decided, and that is the defect this record leaves to its own issue rather
than repairing inside #386.

`_plane_orbit_from_odd_stabilizer` refuses only when the containment is *undecided*
(`len(splittings) > 1` with `certified` false). Here it is decided, and in the
direction that yields two orbits, so the refusal is the wrong outcome for this plane
and is not taken.

## 7. A second route, which drops the continuity step

Section 3 uses the continuity of `chi` to reach the containment. There is a shorter
route that does not: on the real stabilizer of a maximal isotropic plane of a
signature-`(2,2)` space,

  `chi(g) = det(g|_P)`   for every `g` with `g(P) = P`,

so with `det A = 1` from section 2 the containment is immediate and holds for *any*
lattice, not only this one. This was supplied by a second independent worker on the
same problem (member m1 of the run recorded at `.ultramath/smx2b5gws`); its proof is
the `M_2(R)` model `q(X) = det X`, where `P = {X : X e2 = 0}` forces the acting pair
to be `X -> A X B^{-1}` with `B` upper triangular, `det(g|_P) = det A` up to squares,
and the two determinant halves are separated by the product `s_I s_v` of the
reflection in `I` (norm `1`) and in `diag(1,-1)` (norm `-1`).

Verified here, exactly, on eight elements of the real stabilizer built from rational
`A` with `det A = ±1` (each checked to satisfy `g^T G g = G`; `chi` by an explicit
Cartan–Dieudonné decomposition, calibrated on products of two reflections):

```
A [[1,0],[0,-1]]   det A -1   chi -1  (2 reflections)
A [[1,0],[0,1]]    det A  1   chi  1  (unipotent: a square)
A [[0,1],[1,0]]    det A -1   chi -1  (2 reflections)
A [[1,0],[3,1]]    det A  1   chi  1  (2 reflections)
A [[2,1],[1,1]]    det A  1   chi  1  (4 reflections)
A [[-1,0],[3,-1]]  det A  1   chi  1  (4 reflections)
A [[0,1],[-1,0]]   det A  1   chi  1  (4 reflections)
A [[2,1],[3,2]]    det A  1   chi  1  (4 reflections)
```

Both halves are hit (`chi = -1` exactly on the two `det A = -1` elements), so this is
not a vacuous check, and it subsumes the single witness `g1` of section 4. The
sections above are kept as the proof that does not depend on it.
