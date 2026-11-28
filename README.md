# Exponential bounds for stationary meteor flux and ordered tracers

[![Lean · flux budget and tracer boundaries](https://github.com/DannyExperiments/stationary-meteor-flux-and-tracer/actions/workflows/lean.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/stationary-meteor-flux-and-tracer/actions/workflows/lean.yml)
[![Repository verification](https://github.com/DannyExperiments/stationary-meteor-flux-and-tracer/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/stationary-meteor-flux-and-tracer/actions/workflows/verify.yml) [![PDF build](https://github.com/DannyExperiments/stationary-meteor-flux-and-tracer/actions/workflows/pdf.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/stationary-meteor-flux-and-tracer/actions/workflows/pdf.yml) [![Replay verification](https://github.com/DannyExperiments/stationary-meteor-flux-and-tracer/actions/workflows/replay.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/stationary-meteor-flux-and-tracer/actions/workflows/replay.yml) [![Version DOI](visualization/version-doi.svg)](https://doi.org/10.5281/zenodo.24625895)

Do all positive moments of the stationary mass crossing a bond in Burdzy’s one-dimensional meteor process stay bounded uniformly in time? **Yes.** For either sign, the exponential moment of the signed current at parameter 1/2 is at most exp(1/2). The ordered tracer from the preceding conjecture in the same remark also has a uniformly bounded exponential displacement moment, at parameter 1/8, for every deterministic label and time. [Original questions, Remark 5.3(i)](https://link.springer.com/content/pdf/10.1007/s00440-014-0602-8.pdf#page=38) · [Catalog Q2687](https://github.com/10m-u/open-problems-catalog/blob/ca8d4d44ba3db527f19f28928c240168f545ecfe/problems/mathematics/probability-stochastic-processes-part-2.md#q2687)

[Read the three-page paper](paper/manuscript.pdf) · [Mathematical audit](audits/public_safe_reports/MATHEMATICAL_AUDIT.md) · [Literature audit](audits/public_safe_reports/LITERATURE_AUDIT.md)

The proof represents the finite-cycle current by reversed clock labels. Each squared martingale increment is half the squared energy lost by a pairwise averaging step. This bounds the total quadratic variation along every finite history. A two-time estimate and a stationary limit control the flux. Reanchoring the ordered mass boundaries and inverting their half-open intervals give the tracer bound.

## A tracer on a boundary

![Rotating four-site cycle during two successive clock rings. Column heights show mass and the copper column carries label 5/4.](visualization/construction.gif)

Start four sites with mass one. Ring site 0, then site 1. Current through (0,1) changes from 0 to 1/2 to −1/4. After the second ring the boundaries before sites 1 and 2 coincide at 5/4. The label 5/4 moves to site 2 because it belongs to the interval starting there. [Download the offline 3D explorer](https://raw.githubusercontent.com/DannyExperiments/stationary-meteor-flux-and-tracer/v1.0.0/visualization/construction-explorer.zip) · [Illustrated guide](visualization/README.md)

The manuscript proves both estimates analytically. Two exact replays exercise the finite-cycle identities and tracer conventions. [Replay instructions](REPRODUCIBILITY.md) · [Scope](CLAIM_SCOPE_AND_LIMITATIONS.md) · [Citation](CITATION.cff)

## Lean verification

For any finite history of pair-averaging rational coordinates of initial squared norm one, the sum of the squared signed increments is at most one half. Lean also proves both strict tracer-tail event inclusions for a nondecreasing boundary sequence in any linear order, with the stated half-open convention. Construction of the stochastic process, the exponential supermartingale, the stationary limit, and the probability bounds are in the paper. [Lean source and replay](formalization/README.md)
