# Feature specification: Compact exact arithmetic cusp rows

Authority: [#588](https://github.com/dzackgarza/sage-extensions/issues/588), source revision `f8e2136d3f28ef01fbdb2795ebbca78cd5e0587d`, issue updated 2026-12-06T11:21:53Z. The original issue retains its complete acceptance.

For T_Co = ⟨2⟩ ⊕ U(2) ⊕ E8(−2), #588 requires both Otilde(T_Co) and Otilde+(T_Co) to return 189720 plane cusps, each answering representative() with a primitive totally isotropic plane of T_Co. Preserve the actual subgroup, finite-image orbit distinctions, cusp identity and exact line/plane incidence relations.

- FR-001: Preserve the actual mathematical public cusp and representative operations.
- FR-002: Preserve exact line/plane orbit incidence relations; no coarser identity that merges distinct finite-image orbits.
- FR-003: No constructed parent retained per row vertex; on-demand representative materialization must not retain released parents. The full incidence peak must be under 2.5 GiB and fit the required 4 GiB runner.

Original #588 acceptance and measured baseline remain binding; #636–#638 retain their separate obligations. A reduced specimen, prefix or extrapolation is not full certification.
