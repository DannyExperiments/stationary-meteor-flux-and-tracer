# Claims and evidence

| Claim | Evidence |
|---|---|
| Reverse martingale and realized quadratic variation identity | Lemma 2, manuscript; two finite-cycle replays |
| Uniform unit-start and stationary flux bounds | Lemma 2, equation (1), finite-dependence argument and stationary limit, Sections 2–3 |
| Uniform ordered tracer tail | Anchor, deterministic bound (3), strict-index inversion and union over two times, Section 4 |
| Tracer moment at 1/8 and all power moments | Final geometric series, Section 4 |
| Relation to earlier work | Burdzy §5, Aldous–Lanoue, Eide and [literature audit](audits/public_safe_reports/LITERATURE_AUDIT.md) |
| Worked diagram | Two rings at sites 0 then 1, Section 2, [interactive explorer](visualization/index.html), integer replay |

### Scoped Lean result

For any finite history of pair-averaging rational coordinates of initial squared norm one, the sum of the squared signed increments is at most one half. Lean also proves both strict tracer-tail event inclusions for a nondecreasing boundary sequence in any linear order, with the stated half-open convention. Construction of the stochastic process, the exponential supermartingale, the stationary limit, and the probability bounds are in the paper. [Declaration and replay](formalization/README.md)
