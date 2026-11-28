# Lean certificate

`Meteor.quadratic_budget` is checked using Lean 4.30.0 and its standard library.

For any finite history of pair-averaging rational coordinates of initial squared norm one, the sum of the squared signed increments is at most one half. Lean also proves both strict tracer-tail event inclusions for a nondecreasing boundary sequence in any linear order, with the stated half-open convention. Construction of the stochastic process, the exponential supermartingale, the stationary limit, and the probability bounds are in the paper.

[Source](Meteor.lean) · [Verification workflow](../.github/workflows/lean.yml)

To replay from the repository root with Lean 4.30.0 installed, run

```sh
lean -DwarningAsError=true formalization/Meteor.lean
```

The source requests an axiom report. The GitHub Actions workflow downloads the pinned compiler, verifies its SHA-256 and checks the source with warnings treated as errors.
