# The coherent width for several weak eigenvalues

A coherent block reads a very rare population only after enough of the other occupied levels have appeared. When several of those levels are weak on the scale of the block, their populations jointly determine the fraction of local sensitivity that survives.

## Experiment and sharp crossover

Fix the rank and ambient dimension $`r\ge 3`$. The $`k`$ independent inputs have one common unknown eigenbasis $`U\in U(r)`$ and eigenvalues

```math
\boldsymbol\lambda(p)=
\left(1-p-\sum_{i=2}^{r-1}\eta_i,\eta_2,\ldots,\eta_{r-1},p\right).
```

The derivative changes $`p`$ at fixed $`U`$ and fixed background populations $`\eta_i`$. Assume that the first eigenvalue is largest and all others are positive. Let $`\eta_*=\min_{2\le i\le r-1}\eta_i`$. The block device knows the nominal spectrum, and it is held fixed for the derivative. It can use an arbitrary POVM and keep its complete outcome record, including random settings. Every input counts in the normalization $`kJ(p)`$, where $`J(p)=1/p+1/\lambda_1(p)`$ is the single-copy SLD quantum information. Write $`R_k(\boldsymbol\eta,p)`$ for the supremum over devices of the worst-basis fraction.

Take $`k\to\infty`$ with $`p/\eta_*\to0`$ and $`k\eta_i\to a_i\in[0,\infty]`$ for all background levels. If each rate is positive and at least one is finite, then

```math
\boxed{R_k(\boldsymbol\eta,p)\to
G(\boldsymbol a)=\int_0^1\Pr\!\left(\sum_{i=2}^{r-1}E_i\le u\right)\,du.}
```

Each $`E_i`$ is independent with law $`\mathrm{Exp}(a_i)`$. An exponential with parameter $`a`$ has rate $`a`$, $`E_i=0`$ for an infinite rate, and $`E_i=+\infty`$ for a zero rate. The limit is zero when any rate is zero and is one when all rates are infinite. When all rates are positive and at least one is finite, the event that the Schur diagram has $`r`$ rows attains the limit. Several levels of comparable weak population give a qualitatively different onset from the single-weak-level law. At rank four with both rates equal to $`a\gt 0`$,

```math
G(a,a)=1-\frac{2-(a+2)e^{-a}}{a}
       =\frac{a^2}{6}+O(a^3)\quad(a\downarrow0).
```

For any fixed number $`m`$ of equal finite rates, with all other rates infinite, the leading small-rate term is $`a^m/(m+1)!`$. This follows by integrating the order-$`m`$ Erlang cumulative distribution and recovers the quadratic rank-four onset. One finite positive rate reproduces the [qutrit curve](copy-width-crossover.md).

## What the full-row outcome retains

The Schur distribution of a tensor power equals the Robinson–Schensted–Knuth shape distribution of an independent word with those eigenvalue probabilities [OW15](../references/RELATED_WORK.md#ow15). A full-row diagram occurs precisely when the word contains the strictly decreasing subsequence $`r,r-1,\ldots,1`$. Let $`w_k(p)`$ be its probability and $`\beta_k=w_k'(0)`$. At $`p=0`$ the event is impossible. The derivative selects an insertion of one rare letter. The derivative term replacing one letter by minus the dominant label contributes zero, since its word still lacks the rare letter.

Given the insertion, greedily find the required labels in the suffix. After each first occurrence, the unread letters are independent with the same law. The time $`L`$ to finish is the sum of independent geometric waits on the positive integers, with success probabilities $`\lambda_{r-1}(0),\ldots,\lambda_1(0)`$. Summing over all positions gives

```math
\frac{\beta_k}{k}
=\frac1k\sum_{m=0}^{k-1}\Pr(L\le m)
=\mathbb E\!\left[(1-L/k)_+\right].
```

For each positive finite rate the scaled geometric wait converges to an exponential. A wait at a divergent rate goes to zero by its mean, including the dominant-label wait since $`\lambda_1(0)\ge1/r`$. A wait at a zero rate diverges in probability by a union bound on the first $`O(k)`$ trials. Thus this bounded expectation converges to $`G`$.

The second derivative of the product word law has $`\ell^1`$ norm at most $`4k(k-1)`$, since the one-letter law is affine in $`p`$ and its derivative has norm two. Therefore $`|w_k(p)-p\beta_k|\le2k(k-1)p^2`$ and $`|w'_k(p)-\beta_k|\le4k(k-1)p`$. In the positive finite crossover, $`kp\to0`$ and $`G>0`$. The full-row bit then satisfies

```math
\frac{[w'_k(p)]^2}{kJ(p)w_k(p)[1-w_k(p)]}\to G(\boldsymbol a).
```

Both outcomes are included. The argument uses ideal weak Schur sampling, and it makes no claim about a circuit's gate count or working storage.

## A fixed-count bound in the weak subspace

Let an unknown-basis system of dimension $`d\ge2`$ have spectrum $`((1-q)v_1,\ldots,(1-q)v_{d-1},q)`$, where $`v`$ is a positive normalized vector. Fix the number $`n`$ of inputs. Define $`C_n(q,v)`$ as the supremum over POVMs of the Haar-average Fisher information for $`q`$, multiplied by $`q`$. At $`n=0`$ it is zero. Let $`\beta_n(v)`$ be the derivative at zero of the full-row Schur probability for this spectrum. The fixed-count limit, also along sequences with $`v\to v^*`$ of full support, is

```math
\lim_{\substack{q\downarrow0\\v\to v^*}}C_n(q,v)=\beta_n(v^*),
\qquad 0\le C_n(q,v)\le\frac{n}{1-q}.
```

The last inequality follows from the commuting single-copy SLD information $`1/q+1/(1-q)`$. For the limit, refine a POVM by the Schur sector, which commutes with both the state and derivative. Aggregating outcomes can only lower classical Fisher information. On any sector with fewer than $`d`$ rows, the boundary state has nonzero representation block because the background vector has rank $`d-1`$. By irreducibility, the Haar average of that block is a positive scalar identity on the whole isotypic component. Thus for any nonzero positive effect, the boundary probability as a function of the basis is nonzero somewhere. It is real analytic on the connected unitary group, so it is positive almost everywhere.

For a trace-one effect $`E`$, write $`h`$ for its outcome density with respect to POVM trace measure. For the commuting product SLD $`L_{n,q}`$, set $`B_q=q\rho_q^{\otimes n}L_{n,q}^2`$. Quantum Cauchy–Schwarz gives

```math
q(\partial_q h)^2/h \le \mathrm{Tr}(E B_q).
```

In the product eigenbasis, a string with $`l`$ rare letters has SLD eigenvalue $`l/q-(n-l)/(1-q)`$ and state eigenvalue $`q^l(1-q)^{n-l}`$ times a product of background weights. After multiplication by $`q`$ the operator is uniformly bounded for $`0\lt q\le1/2`$ by a constant depending on $`n`$ alone. For each sequence of effects, extract a convergent subsequence by compactness. Along it the density tends to the almost-everywhere positive boundary value of the limiting effect, since also $`v\to v^*`$. The absolute derivative is bounded by $`n`$ through the product rule. Dominated convergence gives a vanishing Haar average of $`q(\partial_qh)^2/h`$. This subsequence argument proves uniformity over effects, including spectrum-dependent choices. On each finite-dimensional sector the POVM trace measure has total mass equal to the dimension, which transfers the bound to all its outcomes, including continuous records.

On the full-row sectors, complete the effects in the same operator bound. At zero only strings with exactly one rare letter survive in $`q\rho_q^{\otimes n}L_{n,q}^2`$. Taking its trace against the full-row projector gives $`\beta_n(v^*)`$ by differentiation, because all derivative terms remaining on the background support vanish under the projector. The full-row bit attains that coefficient by its Fisher formula when $`n\ge d`$, for which the derivative is positive. For $`n\lt d`$ no full-row sector exists, giving zero in the limit. This argument extends the project's [qutrit fixed-block proof](finite-block-obstruction.md) to the conditional spectra needed here.

## Converse on a growing block

Suppose there is at least one finite positive rate and every rate is positive. Let $`F=\{i:0\lt a_i\lt\infty\}`$ and $`A=\sum_{i\in F}a_i`$. Supply the device with the eigenspaces outside the span of those finite-rate rays and the rare ray. For an upper bound one can fix the revealed eigenspaces and average the remaining basis over the corresponding weak unitary group. Enhance the device further by revealing each input's position category through projectors onto the known rays and the weak subspace. The projectors commute with the input state and derivative for this family. A POVM after the flags can reproduce every original distribution by ignoring the flags, since the nonselective projection leaves the input untouched. The worst-basis information is at most the resulting average.

Put $`s_0=\sum_{i\in F}\eta_i`$, $`s=s_0+p`$ and $`q=p/s`$. The positions yield information $`k[1/s+1/\lambda_1(p)]`$. Given any flag string, only its $`N`$ weak inputs depend on the unrevealed basis, and their conditional law is the fixed-count experiment with $`v_i=\eta_i/s_0`$. The known pure inputs can be included as ancillas. The count satisfies $`N\sim\mathrm{Bin}(k,s)`$. The classical Fisher chain rule gives

```math
R_k\le
\frac{1/s+1/\lambda_1(p)}{J(p)}
+\frac{(s_0/s^2)^2}{q kJ(p)}\,
\mathbb E[C_N(q,v)].
```

The two terms account for flag and conditional information respectively. With $`ks\to A`$ and $`kp\to0`$, the first term vanishes and the prefactor of the expectation tends to $`1/A`$. The weak count converges to $`Z\sim\mathrm{Poisson}(A)`$. For any fixed count cutoff the preceding lemma applies since $`v\to(a_i/A)_{i\in F}`$ has full support. The remaining counts are uniformly integrable by the bound $`C_N\le N/(1-q)`$ and the bounded second moment of $`N`$. The limiting upper bound is $`\mathbb E[\beta_Z((a_i/A)_{i\in F})]/A`$.

To evaluate this average, draw Poisson points of rate $`A`$ in a unit interval, marking them independently with labels of probabilities $`a_i/A`$. Given the count and ordered points, the marks form the word in the fixed-count calculation. The derivative $`\beta_Z`$ counts the expected number of insertion positions whose suffix can complete the required background labels in descending order. For a Poisson process, the expectation of a sum over such distinguished points equals $`A`$ times an integral over a uniform insertion time, with an independent unconditioned process of other points. This identity follows by conditioning on count and using $`n\Pr(Z=n)=A\Pr(Z=n-1)`$. After the insertion, the independent marked processes have rates $`a_i`$. The first required mark of each successive type takes an independent exponential waiting time. Averaging over the suffix duration gives

```math
\frac{\mathbb E[\beta_Z((a_i/A)_{i\in F})]}{A}
=\int_0^1\Pr\!\left(\sum_{i\in F}E_i\le u\right)\,du.
```

The fast rates contribute no wait in the lower bound, so the expressions agree.

### Zero and infinite rates

If some rate vanishes, use the enhanced experiment with just one such background ray grouped with the rare ray. Then $`ks\to0`$ and $`q\to0`$. The flag fraction vanishes. The conditional prefactor is at most $`1/(ks)`$ since $`pJ(p)\ge1`$. The single-arrival part is bounded after normalization by $`C_1(q,1)\to0`$, and the multi-arrival part is bounded by $`\mathbb E[N(N-1)]/[(1-q)ks]\to0`$. Together these prove the zero limit.

If every rate diverges, use disjoint measured subblocks of length $`m=\lceil M/\eta_*\rceil`$ for fixed $`M>r`$. Their used fraction tends to one, and $`mp\to0`$ since $`p/\eta_*\to0`$. Meanwhile $`\beta_m/m\ge1-(r-1)/M`$ by the expected geometric wait and $`\lambda_1(0)\ge\eta_*`$. The same Taylor bounds within a subblock give a binary Fisher fraction at least $`1-(r-1)/M-o(1)`$. This statement also allows bounded $`m`$ along a sequence. Sending $`M`$ to infinity and using the QFI upper bound proves the unit limit.

## Comparison and limits

[O’Donnell and Wright](../references/RELATED_WORK.md#ow15) give the Schur test and its word representation for one-sided rank testing. [Gardner et al.](../references/RELATED_WORK.md#gardneretal26) show minimax weak-Schur optimality for invariant hypothesis tests, where averaging a test over bases preserves its inference criterion. Such averaging can discard random-setting information in a local Fisher experiment. The all-POVM bound here takes account of that information before identifying the sharp limit. The earlier [qutrit theorem](copy-width-crossover.md) supplies the one-comparator case. Several finite-rate levels require successive arrivals in one block, which changes the onset and the entire curve.

This result is local in one spectral direction under the stated separation. The [qutrit streaming readout](streaming-qutrit-readout.md) addresses a full Fisher matrix and explicitly prices its workspace for rank three. The present theorem makes no full-tangent, higher-rank streaming or finite-risk guarantee. The [verification guide](../verification/README.md#several-weak-levels) gives the finite calculations.
