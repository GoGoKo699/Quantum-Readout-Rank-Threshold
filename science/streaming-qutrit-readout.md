# Streaming readout of the full qutrit tangent

A large coherent block can retain local sensitivity without storing the whole block. For a nearly pure qutrit, two successive antisymmetric SWAP outcomes prepare states whose comparison reveals the rare population. Two fixed design measurements cover the coherences and complete the Fisher matrix.

## Claim and access

Let the independent input qutrits have density operator $`\rho`$ with unknown eigenbasis and ordered spectrum

```math
a=1-\eta-p,\qquad 0\lt p\le\eta\le 1/16.
```

Fix a block length $`k`$ before receiving any copies. The apparatus processes the block, returns a classical record, and starts the next block with fresh workspace and independent settings. For $`k\ge 8/\eta`$, one fixed apparatus satisfies

```math
I_{\mathrm{stream}}\succeq c_* kJ_\rho,
\qquad
c_* = \frac{(7/8)^2}{6\cdot 168^2}.
```

Here $`J_\rho`$ is the single-copy SLD Fisher matrix on the full eight-dimensional real tangent of traceless Hermitian matrices. The bound holds in every direction and every eigenbasis, including equal weak eigenvalues. The gates and settings depend only on the laboratory basis and the block length. For an installed apparatus with length $`k`$, the guarantee holds at every spectrum with $`8/k\le\eta\le1/16`$. The circuit uses three active data qutrits and a control qubit, with at most one encoded qutrit retained between completed pair tests. Operations and storage are ideal in the theorem.

In the separated regime $`p/\eta\to 0`$, the [scalar converse](copy-width-crossover.md) shows that $`k\eta\to 0`$ loses the rare-population information fraction for some eigenbasis. Thus the order $`1/\eta`$ of the block length is necessary for a uniform constant fraction in every direction in this regime.

## Circuit and record

At the beginning of each block, choose one of the following three modes uniformly and record the choice.

1. **Read individual copies.** On each qutrit choose one of the four standard mutually unbiased bases uniformly and measure in that basis. Record every basis choice and outcome. These projectors form a complex projective 2-design.
2. **Read antisymmetric pairs.** Group the incoming qutrits into disjoint pairs. For each pair, prepare a control in $`|+\rangle`$, apply controlled SWAP and measure the control in the X basis. Store the parity bit. For a negative result, map the antisymmetric pair to one laboratory qutrit and measure it in the same four-basis design, recording setting and outcome. Discard the symmetric pairs.
3. **Compare antisymmetric pairs.** Use the same first pair test and encoding, retaining the encoded state from a negative branch until the next negative branch. Apply a SWAP test to the two encoded qutrits and record its parity. Discard both, and repeat. Keep every first-stage flag, including symmetric outcomes. Discard a final unmatched encoded state when the block ends.

The encoding is a fixed two-qutrit unitary mapping the laboratory vectors $`|i\rangle\wedge|j\rangle`$ with $`i\lt j`$ to three standard qutrit labels tensored with the same fixed state. Extend this map arbitrarily to a unitary on the pair. Discard the now-fixed register. When the next raw pair is loaded, the circuit holds at most the previous encoded qutrit, two current inputs and a control. A retained qutrit typically waits $`1/\tau`$ pair slots for its comparison, where $`\tau`$ is the negative parity probability. The wait can extend to the end of the block.

The record charges all $`k`$ incoming specimens in every mode, including a possible final unused raw copy in the pair modes. Each mode has $`O(k)`$ measurements, fixed-size gate sequences, and classical settings or outcome records. Mode 3 needs at most $`\lfloor k/2\rfloor`$ initial SWAP tests and one further test per two first-stage negatives. The Fisher comparison uses the probability law of the recorded data. Global reconstruction and its finite-sample error are separate statistical tasks.

## Exact Fisher information of the two-stage comparison

A SWAP measurement projects $`\rho\otimes\rho`$ onto the symmetric or antisymmetric subspace of the pair. The unnormalized antisymmetric state, in the encoded basis, is $`A=\wedge^2\rho`$. Its eigenvalues are $`a\eta,ap,\eta p`$, with sum $`\tau`$. Given a negative result, the state is $`A/\tau`$. The probability of a negative comparison on two such states is

```math
\begin{aligned}
\tau&=a\eta+ap+\eta p,\\
\omega&=\frac{(a\eta)(ap)+(a\eta)(\eta p)+(ap)(\eta p)}{\tau^2}
      =\frac{a\eta p}{\tau^2}.
\end{aligned}
```

The first-stage flags are iid, since their tests use disjoint iid pairs. Given all flags, the retained states are a product of copies of $`A/\tau`$. Let $`L=\lfloor k/2\rfloor`$ be the number of first tests. Their number of negatives $`N`$ has law $`\mathrm{Bin}(L,\tau)`$, and $`M=\lfloor N/2\rfloor`$ second tests give independent Bernoulli outcomes conditional on the flags. The Fisher chain rule gives, in any tangent direction $`X`$,

```math
\begin{aligned}
I_{\mathrm{compare}}(X)
  &=L\frac{(d\tau[X])^2}{\tau(1-\tau)}
    +\mu\frac{(d\omega[X])^2}{\omega(1-\omega)},\\
\mu=\mathbb E[M]
  &=\frac{L\tau}{2}-\frac{1-(1-2\tau)^L}{4}.
\end{aligned}
```

The count identity uses $`2\lfloor N/2\rfloor=N-\mathbf 1_{\{N\text{ odd}\}}`$ and the binomial generating function at $`-1`$. The first term accounts for the flag record. In the second term, the conditional sample count is fixed once the flags are observed.

### Two populations at separated weak scales

Work in an eigenbasis of $`\rho`$. Write the diagonal of $`X`$ as $`(-x-y,x,y)`$, and let $`J_{\mathrm{diag}}(X)=x^2/\eta+y^2/p+(x+y)^2/a`$. The invariant polynomials $`\tau`$ and $`a\eta p`$ have zero first derivative in the off-diagonal directions, even at a repeated eigenvalue. Their variations on the diagonal are

```math
\begin{aligned}
d\tau &= (a-\eta)x+(a-p)y,\\
d(a\eta p)&=p(a-\eta)x+\eta(a-p)y,\\
\det D_{(\eta,p)}(\tau,\omega)
  &=\frac{(\eta-p)(a-\eta)(a-p)}{\tau^2}.
\end{aligned}
```

For $`p\le\eta/2`$, the spectral assumptions give $`a\ge7/8`$, $`7\eta/8\le\tau\le3\eta`$, $`\omega\le2p/\eta`$ and $`\det D_{(\eta,p)}(\tau,\omega)\ge1/(28\eta)`$. Also $`L\ge k/3`$, so $`L\tau\ge2`$ and $`\mu\ge L\tau/4\ge k\tau/12`$.

Set $`x=\sqrt\eta\,u`$ and $`y=\sqrt p\,v`$. Define $`F`$ as the two-by-two matrix sending $`(u,v)`$ to the two probability derivatives in the Fisher formula, weighted by the square roots of their respective coefficients after division by $`k`$. Then

```math
|\det F|
\ge \sqrt{\frac{L\mu}{k^2}}\,
     \frac{\sqrt{\eta p}}{\sqrt{\tau\omega}}\,
     \det D_{(\eta,p)}(\tau,\omega)
\ge \frac{1}{168\sqrt{2}}.
```

The SLD information bound on a $`k`$-copy POVM gives $`F^{\mathsf T}F\preceq (8/7)I_2`$, since $`J_{\mathrm{diag}}=u^2+v^2+(\sqrt\eta\,u+\sqrt p\,v)^2/a\le(8/7)(u^2+v^2)`$. The determinant gives a lower bound on the product of the two eigenvalues of $`F^{\mathsf T}F`$. Dividing by the upper bound on the larger eigenvalue and then comparing with $`J_{\mathrm{diag}}`$ gives

```math
\frac{I_{\mathrm{compare}}(X)}{k}
\ge \frac{(7/8)^2}{2\cdot168^2}\,J_{\mathrm{diag}}(X).
```

This proof controls every linear combination of the two population tangents.

## Design measurements cover the remaining directions

For an unnormalized positive qutrit branch $`B`$ with trace $`t\gt0`$ and tangent $`E`$, apply a design POVM with effects $`3w_v|v\rangle\langle v|`$. The projector second moment is $`(I+\mathrm{SWAP})/12`$. Because each denominator $`\langle v|B|v\rangle`$ is at most $`t`$, the branch contributes at least

```math
\frac{(\mathrm{Tr} E)^2+\mathrm{Tr}(E^2)}{4t}
```

to the unconditional Fisher information. Here both applications have full-rank $`B`$, so there are no zero outcome denominators. The complementary branch can only add information.

On a direct input, $`t=1`$ and $`E=X`$. The bound is $`\mathrm{Tr}(X^2)/4`$ per copy. It controls both quadratures of the coherences involving the dominant eigenstate with fraction at least $`7/64`$. Their SLD weights are $`4/(a+\eta)`$ and $`4/(a+p)`$ on the squared off-diagonal matrix elements.

On the antisymmetric branch, take $`B=\wedge^2\rho`$ and $`E=d(\wedge^2\rho)[X]`$. The wedge matrix element joining $`01`$ and $`02`$ is $`aX_{12}`$ in the ordered eigen-wedge basis. Thus $`\mathrm{Tr}(E^2)`$ includes $`2a^2|X_{12}|^2`$ from the coherence between the two weak eigenstates. With $`L/k\ge1/3`$ and $`\tau\le3\eta`$, this bounds the information fraction in that complex direction below by $`49/4608`$.

When $`p\ge\eta/2`$, the wedge design also covers both populations. Its first two diagonal derivatives are

```math
d(a\eta)=(a-\eta)x-\eta y,\qquad
d(ap)=-px+(a-p)y.
```

The coefficient matrix is $`aI_2-(\eta,p)^{\mathsf T}(1,1)`$ and has smallest singular value at least $`a-2\eta\ge3/4`$. The squared wedge norm therefore includes at least $`(9/16)(x^2+y^2)`$ in addition to the weak coherence term. Since $`J_{\mathrm{diag}}\le(3/\eta)(x^2+y^2)`$, the pair design contributes at least $`kJ_{\mathrm{diag}}/192`$. The sum of squared diagonal and off-diagonal entries bounds arbitrary mixtures of the directions, including when $`p=\eta`$ and one may choose any eigenbasis on the degenerate weak plane.

The mode coin has no state dependence and is observed, so the full Fisher information averages the three mode informations. For separated populations the comparison mode supplies the population bound. For comparable populations the wedge design supplies it together with the weak coherence bound. The raw design supplies the two strong coherence bounds in both regimes. Combining these estimates gives the stated $`c_*`$. The proof uses a conservative constant.

## The scalar crossover with constant workspace

Take $`\eta\downarrow0`$, $`p/\eta\to0`$ and $`k\eta\to s\in(0,\infty)`$. Along the tangent that varies $`p`$ at fixed $`\eta`$, one has $`\tau/\eta\to1`$, $`\omega/(p/\eta)\to1`$ and $`\eta\,\partial_p\omega\to1`$. Also $`L\tau\to s/2`$, so $`\mu\to(s-1+e^{-s})/4`$. The first-stage contribution, divided by $`k(1/p+1/a)`$, vanishes. The second-stage contribution gives

```math
\frac{I_{\mathrm{compare}}(\partial_p)}{k(1/p+1/a)}
\longrightarrow \frac14\left(1-\frac{1-e^{-s}}{s}\right)
=\frac14g(s).
```

This fraction is for the comparison mode alone. The all-direction readout spends one third of its blocks on that mode. The eigenbasis-independent second-stage Bernoulli probability is proportional to $`p/\eta`$, and the expected number of usable comparisons supplies the same crossover function as the optimal scalar Schur result.

As a consistency check, a second-stage negative certifies rank three in the ideal qutrit model. At rank at most two there are either no first-stage negatives or the encoded state is pure. At rank three, $`\tau`$ is of order $`\eta+p`$ and $`\omega`$ of order $`p/(\eta+p)`$ on the ordered qutrit simplex. A binomial lower tail for $`N`$ followed by the conditional Bernoulli bound gives detection probability $`1-\delta`$ with $`O(\log(1/\delta)/p)`$ copies, under a supplied lower bound on $`p`$. Streaming antisymmetric growth already gives the same one-sided testing order [BBCGLM26](../references/RELATED_WORK.md#bbcglm26). The distinct result here is the full local Fisher bound and the exact two-stage information law.

## Sensitivity to a specified reporting error

Suppose the second-stage test is ideal and its reported bit alone is independently flipped with known probability $`e\le1/2`$. Then its observed negative probability is $`\omega_e=e+(1-2e)\omega`$. Its Fisher information is multiplied by

```math
\frac{(1-2e)^2\omega(1-\omega)}{\omega_e(1-\omega_e)}.
```

For $`\omega\downarrow0`$, keeping this factor bounded below by a positive constant requires $`e=O(\omega)`$ and this order suffices. The separated regime has $`\omega`$ of order $`p/\eta`$. First-stage errors, imperfect encoding and memory noise require separate analysis. The guarantee above is for ideal operations and a regular full-rank tangent.

The [finite checks](../verification/README.md#streaming-qutrit-readout) reproduce the two-stage score, verify the design moment and compare the eight-direction Fisher matrix with the SLD form on representative spectra and eigenbases.
