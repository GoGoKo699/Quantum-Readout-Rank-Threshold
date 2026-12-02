# The sharp two-copy fraction at rank two

In ambient dimension $`d\ge3`$, a fixed two-copy readout can retain at least one quarter of the pair SLD Fisher information uniformly over rank-two states with unknown support. The constant is sharp even if the apparatus knows the two occupied eigenvalues. For every positive smaller eigenvalue $`b`$, the construction retains at least $`(1+b)/4`$. That exceeds the $`1/4`$ ceiling for adaptive single-copy readout with all pilot records counted. Finite readouts can approach the uniform two-copy constant arbitrarily closely.

The apparatus resolves SWAP parity and uses a different POVM in each branch. Tensor-square effects in the symmetric sector and Slater-determinant effects in the antisymmetric sector are established [Zhu–Hayashi](../references/RELATED_WORK.md#zh18) primitives. Their Eq. (5) gives the symmetric branch identity used below. The result here is the full moving-support calculation for rank-two states, the matching bound over all pair POVMs, and the finite readout approximation. The [finite Clifford guarantee](two-copy-readout.md) continues to apply to its own apparatus.

## Branch measurements and full Fisher matrix

Write the occupied eigenvalues as $`a=1-b\ge b\gt0`$, with orthonormal eigenvectors $`u_1,u_2`$ and support $`W`$. For a regular tangent $`A`$, use this basis and an arbitrary basis of $`W^\perp`$. Set $`x=A_{22}=-A_{11}`$, $`z=A_{12}`$ and $`w_i=P_{W^\perp}Au_i`$ for $`i=1,2`$. The kernel-to-kernel block is zero. The pair benchmark is

```math
J_2(A)=\frac{2x^2}{ab}+8|z|^2+\frac{8\|w_1\|^2}{a}+\frac{8\|w_2\|^2}{b}.
```

**Symmetric branch.** Use effects $`D_+|y,y\rangle\langle y,y|\,d\nu(y)`$, where $`D_+=d(d+1)/2`$ and $`\nu`$ is a projective 2-design of mass one. The effects integrate to the symmetric-sector identity. The probability density is $`D_+\langle y|\rho|y\rangle^2`$, so the factors of $`\langle y|\rho|y\rangle`$ cancel in the score. If that probability is zero, $`y`$ is in the kernel and $`\langle y|A|y\rangle=0`$. The second moment gives

```math
I_+(A)=4D_+\int \langle y|A|y\rangle^2\,d\nu(y)
      =2\mathrm{Tr}(A^2).
```

This is the symmetric branch contribution with its probability included.

**Antisymmetric branch.** Store the SWAP flag. The antisymmetric input has probability $`ab`$ and normalized vector $`\psi=u_1\wedge u_2`$, with normalized wedge convention. Choose a Haar-random one-particle unitary $`U`$, measure the wedge basis $`\{Ue_i\wedge Ue_j:i\lt j\}`$, and retain $`U,i,j`$. The horizontal derivative of the normalized wedge lies in $`W\wedge W^\perp`$ and is

```math
\dot\psi=(w_1/a)\wedge u_2+u_1\wedge(w_2/b).
```

This follows by differentiating the support projection, whose occupied-to-kernel block is $`P_{W^\perp}A(\rho|_W)^{-1}`$. The formula also holds at $`a=b`$ because rotations within the occupied plane affect only the phase of the wedge.

For a unit horizontal tangent $`v`$ and wedge effect ray $`\phi`$, set $`s=\langle\phi|\psi\rangle`$ and $`t=\langle\phi|v\rangle`$. The score contributions of $`v`$ and $`iv`$ sum to $`4|t|^2`$ if $`s\ne0`$. For each wedge-basis label the overlap is real analytic in $`U`$ and is nonzero at some unitary. Its zeros have Haar measure zero. Completeness therefore gives $`I_{\rm wedge}(v)+I_{\rm wedge}(iv)=4`$. The one-particle unitary $`P_W+iP_{W^\perp}`$ fixes $`\psi`$ and sends $`v`$ to $`iv`$. Covariance gives equality of the two informations, so $`I_{\rm wedge}(v)=2`$, one half of the conditional pure-state QFI. Homogeneity extends this formula to every horizontal tangent.

The derivative of the antisymmetric probability is $`(a-b)x`$. The score in its conditional record has mean zero. The complete antisymmetric contribution is therefore

```math
I_-(A)=\frac{(a-b)^2x^2}{ab}
          +2ab\left(\frac{\|w_1\|^2}{a^2}+\frac{\|w_2\|^2}{b^2}\right).
```

Adding the branches gives the following coefficients of the readout relative to $`J_2`$ on each real tangent subspace.

| Tangent subspace | Fraction of pair QFI |
|---|---:|
| Occupied populations | $`1/2`$ |
| Occupied coherence | $`1/2`$ |
| Strong occupied-to-kernel rotation | $`(1+a)/4`$ |
| Weak occupied-to-kernel rotation | $`(1+b)/4`$ |

The branch formulas are quadratic identities with no cross terms between these subspaces. Thus $`I\succeq(1+b)J_2/4`$ on the full tangent, including equal occupied eigenvalues. In dimension two the support is fixed and the surviving fraction is $`1/2`$, as in the established qubit result.

## Why no pair measurement guarantees more than one quarter

At a fixed $`b`$, give the apparatus the nominal spectrum. Take the state spectrum $`(a,b,0,\ldots,0)`$ in a Haar-distributed basis $`U`$, and consider the two real quadratures of a rotation from $`Ue_2`$ to $`Ue_3`$. Their derivatives are $`bH`$ with $`H=|2\rangle\langle3|+|3\rangle\langle2|`$ and its imaginary counterpart, conjugated by $`U`$. Each has pair QFI $`8b`$.

The state and derivatives commute with SWAP. Refining an arbitrary POVM by parity can only increase its information. We bound the symmetric and antisymmetric records of this refinement.

**Symmetric record.** For a positive symmetric effect $`E`$ of trace one, write $`q_b=\mathrm{Tr}(E\rho^{\otimes2})`$, with the derivative $`\dot q_b`$ taken along the chosen quadrature. The single-copy SLD is $`2H`$. With the pair SLD $`L_2=2(H\otimes I+I\otimes H)`$, Cauchy–Schwarz gives $`\dot q_b^2/q_b\le\mathrm{Tr}(E L_2\rho^{\otimes2} L_2)`$. Because $`H\rho H=b|3\rangle\langle3|`$, the right-hand side is at most $`16b`$. Also $`|\dot q_b|\le2b`$ by the operator norm of the pair derivative.

If a sequence of such effects $`E_b`$ converges to $`E_0`$ as $`b\downarrow0`$, then $`q_b`$ converges to $`\langle Ue_1,Ue_1|E_0|Ue_1,Ue_1\rangle`$. This analytic function is positive for Haar-almost every $`U`$: pure tensor squares span the symmetric sector, so it cannot vanish identically for a positive trace-one $`E_0`$. The normalized score contribution $`\dot q_b^2/(bq_b)`$ therefore tends to zero almost everywhere. The bound by 16 permits dominated convergence. Compactness of the trace-one positive effects makes the Haar-averaged convergence uniform over all effects, since a sequence violating uniform convergence would have a convergent subsequence. For an arbitrary POVM use its trace measure, with total mass $`D_+`$ and trace-one effect densities. This gives $`\mathbb{E}_U I_+=o(b)`$ for each quadrature uniformly over the POVM, including spectrum-dependent choices and continuous records.

**Antisymmetric record.** Its weight $`ab`$ is constant under these rotations. At a given orientation the two wedge quadratures are $`v`$ and $`iv`$, where $`\|v\|=1`$. For every POVM on the pure wedge, the sum of their conditional informations is at most four. To see this, refine to rank-one effects by diagonalizing densities or apply positivity directly: for an effect $`F`$ with $`\langle\psi|F|\psi\rangle\gt0`$, the sum of the two score contributions is

```math
\frac{4|\langle\psi|F|v\rangle|^2}{\langle\psi|F|\psi\rangle}
 \le 4\langle v|F|v\rangle .
```

Integrating uses completeness. The same inequality holds under the zero-probability score convention. Averaging the two normalized tangent scores gives at most $`(2ab+o(b))/(8b)=a/4+o(1)`$, also after the Haar orientation average. Some tangent and orientation have at most this fraction. Taking $`b\downarrow0`$ proves

```math
\sup_{\mathcal M}\inf_{\rho,A\ne0}
\frac{I_{\mathcal M}(\rho^{\otimes2};A)}{J_2(\rho;A)}=\frac14,
\qquad d\ge3.
```

The arbitrary-POVM bound controls the limit uniformly over spectrum-dependent choices, while the attaining apparatus is independent of the spectrum.

## Finite readouts approaching the optimum

The symmetric branch already has finite 2-design realizations. In the wedge branch each one-particle setting $`U`$ gives a complete orthonormal wedge measurement, so any mixture of finitely many settings is exactly normalized. To choose a mixture with a uniform information guarantee, use the following bounded continuous integrand. For each wedge basis ray let $`s_{ij}`$ and $`t_{ij}`$ be its overlaps with $`\psi`$ and a unit horizontal tangent $`v`$. For $`\delta\gt0`$ set

```math
F_\delta(U,\psi,v)=
\sum_{i\lt j}\frac{4\mathrm{Re}(\overline{s_{ij}}t_{ij})^2}{|s_{ij}|^2+\delta}.
```

It is bounded by four and underestimates the ordinary information integrand. Its Haar average increases to two as $`\delta\downarrow0`$. This convergence is uniform on the compact bundle of unit horizontal tangents, by continuity for every $`\delta\gt0`$ and monotone convergence to the continuous constant limit. With $`\delta`$ fixed, uniform continuity on the product of that bundle and the unitary group lets a finite partition of the group approximate the integral uniformly. Use one unitary per cell, weighted by the cell's Haar mass. Hence for any $`0\lt\varepsilon\lt1/4`$, a finite apparatus has conditional wedge information at least $`(1/2-\varepsilon)`$ times its QFI for every allowed state and tangent.

After multiplying by the branch probability, the rank-two pair guarantee is at least $`(1+b)/4-a\varepsilon/2`$, and therefore at least $`1/4-\varepsilon/2`$ uniformly. Given a positive lower bound $`b_{\min}`$ on the smaller occupied eigenvalue, any $`\varepsilon\lt b_{\min}/[2(1-b_{\min})]`$ suffices for a strict separation from adaptive single-copy readout throughout that promised range. The proof specifies a finite-outcome approximation and leaves implementation noise, synthesis costs and estimator risk as separate questions.

## Fully counted single-copy ceiling

At a fixed rank-two state, take the real support-rotation tangent space with $`4(d-2)`$ coordinates. For a positive one-copy effect $`E`$ of probability $`p=aE_{11}+bE_{22}`$, each null coordinate $`j`$ contributes

```math
\frac{a|E_{1j}|^2+b|E_{2j}|^2}{p}\le E_{jj}
```

to the trace of Fisher information normalized by the SLD benchmark on that subspace. The inequality follows from positivity, after summing the two real quadratures of each occupied-to-null coherence. Completeness gives a normalized trace budget of $`d-2`$ per copy. For adaptive single-copy protocols, condition on the whole previous classical history. The same budget applies to the conditional POVM and the Fisher chain rule adds the budgets. A full-matrix guarantee $`I_{\rm total}\succeq cNJ`$ on $`N`$ copies implies $`4cN(d-2)\le N(d-2)`$, and hence $`c\le1/4`$. The dark-ray-only submodel has fewer tangent directions, and its readout optimum is a different question.

## Checks

[The verifier](../verification/verify_sharp_rank_two.py) uses a qutrit mutually unbiased basis design to check the exact symmetric branch matrix, verifies the antisymmetric probability and derivative in higher dimension, and checks the Slater wedge's two quadratures with matched random settings. The sharp upper bound and uniform finite approximation follow from the analytic arguments above.
