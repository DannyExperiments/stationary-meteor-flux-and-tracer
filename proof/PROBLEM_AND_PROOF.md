# Q2687: Uniform exponential moments for stationary meteor flux

## Exact target and result

Krzysztof Burdzy, *Meteor process on ℤᵈ*, Probability Theory and Related Fields 163 (2015), 667–711, [published Remark 5.3(i), printed p. 704, PDF p. 38](https://link.springer.com/content/pdf/10.1007/s00440-014-0602-8.pdf#page=38), last sentence:

> Similarly, we believe that the uniform bound in Theorem 5.1 can be extended to every moment of \(F_t^0\).

In the one-dimensional stationary meteor process, site \(x\) rings at independent rate one and transfers half its pre-ring mass to each neighbor. A ring of site 0 adds half of its pre-ring mass to \(F_t^0\), and a ring of site 1 subtracts half of its mass; the initial flux is zero. The starting law is \(Q_\infty\), as in [Theorem 5.1, printed p. 699, PDF p. 33](https://link.springer.com/content/pdf/10.1007/s00440-014-0602-8.pdf#page=33).

**Result.** For either sign and every \(t\ge0\), \(\mathbb E_{Q_\infty}\exp(\pm F_t^0/2)\le e^{1/2}\). In particular \(\sup_t\mathbb E_{Q_\infty}\exp(|F_t^0|/2)\le 2e^{1/2}\). This proves the indexed flux claim, not the distinct tracer-displacement sentence preceding it.

## 1. Forward flux coordinates on a finite cycle

Place the process on an oriented cycle of \(L\ge4\) vertices with initial masses all 1. Let \(Y_i(u)\) be cumulative net rightward flux across \((i,i+1)\) from time 0 to \(u\), with indices modulo \(L\). Conservation at each vertex gives
\[
M^i_u=1+Y_{i-1}(u)-Y_i(u).
\]
At a ring of vertex \(i\), the coordinate \(Y_{i-1}\) decreases by \(M^i_{u-}/2\), and \(Y_i\) increases by the same amount. Writing \(A_i\) for the symmetric linear map that replaces coordinates \(i-1,i\) by their average and fixes the rest, this update is
\[
Y\longmapsto A_iY+b_i,\qquad b_i=(e_i-e_{i-1})/2.
\]
All flux coordinates are initially zero. This representation uses the actual integrated flux, with no arbitrary time-dependent additive constant.

## 2. Time reversal, bounded quadratic budget, exponential moment

At a fixed deterministic time \(u\), condition on the number \(K\) of rings. The ordered ring labels are i.i.d. uniform on the cycle, since each vertex clock has the same rate and independent marks follow superposition. The reverse sequence \(I_1,\ldots,I_K\) is likewise i.i.d. uniform, conditional on \(K\). For any chosen bond \(j\), expand the affine products for its flux in reverse order. Because each \(A_i\) is symmetric, the exact expression is
\[
Y_j(u)=S_K=\sum_{k=1}^{K} Z_k,\qquad
p_0=e_j,\quad p_k=A_{I_k}p_{k-1},\quad Z_k=\langle p_{k-1},b_{I_k}\rangle.
\]
Given \(K\) and prior reverse labels, \(\mathbb E[Z_k\mid I_1,\ldots,I_{k-1},K]=0\) since \(\sum_i b_i=0\). Each \(p_k\) is a probability vector, so \(|Z_k|\le 1/2\). Crucially a single averaging update with entries \(a,b\) decreases the squared Euclidean norm by \((a-b)^2/2\), which here equals \(2Z_k^2\). Thus pathwise
\[
\sum_{k=1}^K Z_k^2=\tfrac12(1-\|p_K\|_2^2)\le\tfrac12.
\]

For \(|z|\le 1/2\), \(e^{z-z^2}\le 1+z\): the derivative of \(\log(1+z)-z+z^2\) is \(z(1+2z)/(1+z)\), and the expression attains its minimum zero at 0 on this interval. Apply this both to \(Z_k\) and \(-Z_k\). The mean-zero property shows that \(\exp(\pm S_k-\sum_{l\le k}Z_l^2)\) is a nonnegative reverse-filtration supermartingale conditional on \(K\). Hence \(\mathbb E e^{\pm Y_j(u)}\le e^{1/2}\), uniformly in \(L,j,u\). Cauchy–Schwarz gives
\[
\mathbb E\exp\!\big(\pm(Y_j(s+t)-Y_j(s))/2\big)
\le (\mathbb E e^{\pm Y_j(s+t)}\,\mathbb E e^{\mp Y_j(s)})^{1/2}\le e^{1/2}.
\]
There is no independence assumption between the two endpoint fluxes.

## 3. Infinite volume and stationary initial law

For any fixed finite time horizon \(T\), the flux at the bond \((0,1)\), on any subinterval of \([0,T]\), is a function of finitely many clocks and finitely many initial masses almost surely on ℤ. To see this directly, trace the dependencies of the masses at 0 and 1 backwards, starting from time \(T\) and retaining all earlier vertical times on each reached site. A neighboring ring can bring in a dependency only across a nearest-neighbor step with a strictly earlier Poisson ring time than the preceding steps. To reach distance \(r\) from \(\{0,1\}\) there must be a descending ordered chain of \(r\) such rings with nearest-neighbor sites and initial bottom-layer site in \(\{0,1\}\). There are at most \(2\cdot2^r\) spatial sequences to check. The expected number of ordered ring tuples along each fixed sequence is \(T^r/r!\) by Poisson factorial moments, also for repeated sites because the required times are distinct. The resulting upper bound \(2(2T)^r/r!\) tends to zero. For the flux itself the additional queried clocks at 0 and 1 are already inside the starting set.

Couple increasing cycles to the line by using the line clocks in the corresponding labeled central intervals. Once the interval encloses the finite line dependency cluster with a buffer site, the bond flux on the subinterval agrees exactly with that on the line from unit initial masses. Fatou therefore transfers the above exponential bound to unit-start flux increments on the line, for every fixed \(s,t\). These constants are independent of \(s,t\).

By [published Corollary 4.2, printed p. 698, PDF p. 32](https://link.springer.com/content/pdf/10.1007/s00440-014-0602-8.pdf#page=32), the unit-start mass field at time \(s\) converges in distribution in the countable product topology to \(Q_\infty\) as \(s\to\infty\). Constant unit masses meet its i.i.d. mean-one hypotheses. Future clocks after each deterministic \(s\) are independent of that field. For any fixed \(t\), use a common future clock realization on \([0,t]\) and couple the initial fields along integer \(s\to\infty\) to converge coordinatewise almost surely (Skorokhod representation on the Polish countable product). Conditional on the clocks, flux over this interval is a continuous linear function of a finite collection of those input masses, by the same dependency argument. Therefore the coupled flux increments converge almost surely to stationary \(F_t^0\); Fatou yields the claimed exponential moment bound. All positive moments are bounded since \(x^\alpha\le (2\alpha/e)^\alpha e^{x/2}\) for \(x\ge0\) and \(\alpha>0\).

# Q2687 supplement: uniform exponential tails for Burdzy's ordered tracer

This resolves the companion tracer conjecture in [Burdzy, Remark 5.3(i), printed p. 704, PDF p. 38](https://link.springer.com/content/pdf/10.1007/s00440-014-0602-8.pdf#page=38), immediately before the indexed flux conjecture. The source explicitly requests a uniform bound “for all y ∈ R and t ≥ 0” on every positive moment of tracer displacement. The exact definition of the tracer is on [printed p. 703, PDF p. 37](https://link.springer.com/content/pdf/10.1007/s00440-014-0602-8.pdf#page=37). This is an unindexed companion to #80, not another numbered result.

## Claim

For each fixed deterministic real label y, let H_t^y be its site according to the ordered-mass assignment, with the initial zero boundary anchored at site 0 as in the paper. Uniformly in y and t≥0, for every integer r≥1,
```
P(|H_t^y − H_0^y| > 2r) ≤ 4 exp((1−r)/2).
```
In particular a fixed positive exponential moment, such as that with exponent 1/8, is uniformly bounded.

## Boundary bound and inverse

Use the result of §2–§3 of the #80 flux proof: from unit deterministic masses on the line, for each deterministic site i and time u, the cumulative flux Y_i(u) satisfies E exp(±Y_i(u))≤exp(1/2). This one-endpoint bound passes from cycles to the line by exactly the same fixed-time localization as the increment bound. Also use the unit-start convergence to Q∞ from Burdzy's Corollary 4.2.

Write B_t^k for Burdzy's boundary between k−1 and k, so B_0^0=0, B_0^(k+1)−B_0^k=M_0^k. A ring of site i replaces B^i and B^(i+1) by their common average and keeps all other boundaries unchanged. Therefore B_t^k=B_0^k−F_t^(k−1). This also shows that the boundaries stay nondecreasing.

In the unit-start process, the boundaries initially equal k and are k−Y_(k−1)(u) at time u. Recenter the mass process at a deterministic time s by subtracting its boundary at k=0 at that time. Then over the subsequent interval the boundaries are
```
B_(s,t)^k = k − Y_(k−1)(s+t) + Y_(−1)(s).
```
Cauchy–Schwarz and the uniform unit-start endpoint bound give
```
E exp(±(B_(s,t)^k−k)/2) ≤ exp(1/2).
```
The recentering is essential: the limit is the tracer field with the paper's prescribed anchor, not a randomly shifted label system. For fixed k and t, the recentered boundary is a finite signed sum of mass coordinates at s minus the flux across (k−1,k) in (s,s+t]. Use the #80 localization and weak convergence of the unit-start field, coupled with independent future clocks, to get convergence in distribution of this expression to B_t^k under Q∞ along integer s→∞. Fatou or the lower-semicontinuous expectation bound gives E exp(±(B_t^k−k)/2)≤exp(1/2), for every deterministic k,t. At any fixed t the bound also implies B_t^k→±∞ as k→±∞ almost surely (sum the tail bounds in |k|); thus the half-open interval convention locates every fixed label, even if some intervals are empty.

Take m=floor(y) and integer r≥1. On the strict upper event H_t^y>m+r, integrality gives H_t^y≥m+r+1. By monotonicity B_t^(m+r+1)≤y<m+1, a downward deviation strictly exceeding r at the deterministic index m+r+1. On H_t^y<m−r one likewise has B_t^(m−r)>y≥m, an upward deviation strictly exceeding r. The two signed boundary moment estimates and Markov's inequality give P(|H_t^y−m|>r)≤2exp((1−r)/2). Apply at t and 0 with the same m and use the triangle inequality to obtain the displayed claim. This does not invoke any unconditional flux estimate at the random site H_0^y. Summing the exponential tail yields the asserted 1/8 moment and every power moment. No independence between the two times is used.

The manuscript gives the explicit geometric-series bound for the exponential moment and a worked four-site example. [Manuscript](../paper/manuscript.pdf) · [Literature audit](../audits/public_safe_reports/LITERATURE_AUDIT.md)
