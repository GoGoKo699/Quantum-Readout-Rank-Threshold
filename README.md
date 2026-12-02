# Quantum Readout Rank Threshold

**How many copies must a fixed quantum readout process jointly to preserve local sensitivity without knowing the state's eigenbasis?**

A source emits identical copies of an unknown state. Each run uses the same apparatus on a fixed coherent block and keeps its complete classical record. The goal is to preserve a constant fraction of the SLD quantum Fisher information in every regular parameter direction. The attainable guarantee depends on rank and the block length.

| State family | Fixed coherent block | Uniform information guarantee |
|---|---:|---|
| Pure states | One copy suffices | Established projective 3-design result |
| Rank-two states, ambient dimension at least three | Two copies are necessary and sufficient | Sharp uniform fraction of one quarter |
| Rank-three qutrit states | No fixed finite block suffices | The worst-case fraction can approach zero |

The pure-state baseline is prior work [ZC26](references/RELATED_WORK.md#zc26). Two-copy universal qubit readout is also established [ZH18](references/RELATED_WORK.md#zh18). The rank-two theorem here includes an unknown moving support in an arbitrary ambient dimension and no lower bound on the smaller eigenvalue.

## Two copies preserve rank-two sensitivity

The [sharp rank-two readout](science/sharp-rank-two-readout.md) resolves SWAP parity, reads the symmetric branch with tensor-square design effects, and reads the antisymmetric branch in a random Slater basis. If the smaller occupied eigenvalue is $`b`$, this fixed apparatus retains

```math
I_{\mathrm{readout}}\succeq\frac{1+b}{4}J_2,
\qquad J_2=2J.
```

The constant one quarter is sharp uniformly over rank-two states in any ambient dimension at least three. The converse covers arbitrary two-copy POVMs, including apparatus designed for the nominal spectrum. A finite-outcome readout approaches the same uniform constant to arbitrary precision. The continuous apparatus exceeds the fully counted adaptive single-copy ceiling for every positive occupied spectrum.

A separate [finite Clifford construction](science/two-copy-readout.md) measures a projective 3-design on the full pair register in both branches. It retains the parity bit, random setting and final outcome. For every smooth rank-two model,

```math
I_{\mathrm{readout}}\succeq\frac1{12}J_2,
\qquad J_2=2J.
```

The antisymmetric branch is a pure state encoding the occupied support. Its probability supplies spectral information, while the symmetric branch covers the remaining tangent directions. Every attempt consumes two copies; all branch probabilities and outcomes enter the bound.

On qubit registers, the protocol uses a SWAP-test ancilla and random Clifford gates. This is an efficient physical readout under the stated circuit model. General classical estimation complexity is separate.

## Paid calibration and an exact two-copy comparison

The sister project [Calibrated Quantum Readout](https://github.com/GoGoKo699/Calibrated-Quantum-Readout) determines the sharp calibrated single-copy fraction. Its [paid-calibration analysis](https://github.com/GoGoKo699/Calibrated-Quantum-Readout/blob/67071bb77deb232a02d48968d7c52adfd817f367/science/paid-calibration.md) counts the entire pilot record and separates strong- from weak-eigenvector errors near a small occupied eigenvalue. This repository supplies the exact [continuous-Haar pair comparison](science/haar-pair-readout.md).

For a rank-two qutrit $`\rho_b=\mathrm{diag}(1-b,b,0)`$, parity followed by continuous Haar readout has full-model fraction $`c_H(b)\gt1/4`$ for every sufficiently small $`b\gt0`$, tending to $`1/4`$ as $`b\downarrow0`$. Every protocol measuring fresh copies separately, with classical adaptation and calibration records counted, has fraction at most $`1/4`$. Thus this continuous pair apparatus strictly exceeds the adaptive single-copy ceiling near the boundary. The proof uses exact branch information and all seven tangent directions.

The Haar apparatus is distinct from the finite Clifford implementation above. The result does not assign the finite design a sharp constant, order finite-sample estimation risks, or assume a crossover law in calibration budget.

## Rank three defeats every fixed block

For the unknown-basis qutrit family

```math
\rho_{\eta,p,U}
=U\mathrm{diag}(1-\eta-p,\eta,p)U^\dagger,
\qquad 0\lt p\lt \eta\le1/4,
```

consider information about the rare eigenvalue $`p`$. The converse permits every POVM on a fixed finite block of $`k`$ copies, including continuous outcomes and knowledge of the nominal spectrum.

Only Schur sectors with three rows can retain the leading $`1/p`$ information. Their coefficient is explicit:

```math
\beta_k(\eta)
=\sum_{m=0}^{k-1}\left[
1-\sum_{j=0}^m(1-\eta)^j\eta^{m-j}
\right].
```

The optimum worst-eigenbasis fraction tends to $`\beta_k(\eta)/k`$ as $`p\downarrow0`$ with $`k,\eta`$ fixed. A binary Schur-sector measurement attains this coefficient. For every fixed $`k`$, the fraction then tends to zero as $`\eta\downarrow0`$. This exact optimum concerns the displayed spectral tangent and the stated iterated limit.

## How wide must a coherent block be?

When the two smaller eigenvalues shrink with $`p/\eta\to0`$, the [growing-block theorem](science/copy-width-crossover.md) gives the optimal worst-basis fraction of Fisher information about $`p`$:

```math
R_k(\eta,p)\longrightarrow g(a)=1-\frac{1-e^{-a}}a,
\qquad k\eta\to a\in(0,\infty).
```

The fraction tends to zero when $`k\eta\to0`$ and to one when $`k\eta\to\infty`$. Retaining half takes a coherent block of about $`1.594/\eta`$ copies in this limit. The three-row Schur test reaches the curve at finite positive $`a`$. The converse covers any block measurement, including an apparatus designed for the nominal spectrum.

The crossover depends on how often the block encounters the other weak eigenstate. Even if the dominant eigenvector is supplied, the unknown basis in the weak plane costs one weak arrival in each nonempty block at leading order. The resulting Poisson average sets the limiting information fraction.

## Rank-three streaming readout

For qutrit eigenvalues $`(1-\eta-p,\eta,p)`$ with $`0\lt p\le\eta\le1/16`$, the [streaming circuit](science/streaming-qutrit-readout.md) preserves a uniform positive fraction of the full eight-direction SLD Fisher matrix when $`k\ge8/\eta`$. It uses three active data qutrits and one control qubit. At most one encoded qutrit persists between completed pair tests.

1. Randomly select and record one of three modes. Measure each input in a uniformly chosen qutrit mutually unbiased basis, or apply a SWAP test to each disjoint pair.
2. In the pair modes, record every SWAP parity. Encode each antisymmetric output into one qutrit. In one mode measure that qutrit in a random basis. In the other mode SWAP-test successive encoded outputs in pairs and record their parity.
3. Return every setting, flag and outcome. Charge all supplied copies, including those with symmetric or unmatched outcomes. Start each block with fresh workspace.

The two-stage SWAP mode alone retains one quarter of the optimal scalar crossover curve in the separated limit. The fixed design measurements protect the other directions. Control and storage are ideal. A [reporting-error calculation](science/streaming-qutrit-readout.md#sensitivity-to-a-specified-reporting-error) quantifies how spurious antisymmetric reports can mask a rare population.

## Several weak levels change the width law

The [fixed-rank crossover](science/multiple-weak-levels.md) treats one rare eigenvalue and several other weak populations. In a block with k inputs, each background population with a finite positive k-scaled rate contributes an exponential waiting time. The optimal Fisher fraction is the expected fraction of the block left after those waits, clipped at zero. With two equal weak rates, the fraction starts quadratically in the rate, as opposed to the linear qutrit case. A full-row Schur outcome reaches the limit, and the converse permits all block POVMs with the full record retained.

## Read the science

| Question | Authoritative account |
|---|---|
| What is the experiment and exact classification? | [Model and claims](science/model.md) |
| What is the optimal uniform rank-two fraction? | [Sharp pair readout, converse and finite approximation](science/sharp-rank-two-readout.md) |
| What does the finite Clifford apparatus guarantee? | [Construction and complete proof](science/two-copy-readout.md) |
| What does exact pair information say near a shrinking occupied eigenvalue? | [Haar pair readout and adaptive single-copy comparison](science/haar-pair-readout.md) |
| Why does the converse cover every finite-block POVM? | [Finite-block obstruction](science/finite-block-obstruction.md) |
| What information survives at fixed block size? | [Exact singular coefficient](science/singular-information.md) |
| How fast must the coherent block grow? | [Exact rank-three crossover](science/copy-width-crossover.md) |
| How do several weak levels jointly set the width? | [Fixed-rank crossover](science/multiple-weak-levels.md) |
| How can a growing block cover the entire qutrit tangent? | [Streaming circuit and full Fisher bound](science/streaming-qutrit-readout.md) |
| What do block size, calibration and sensitivity mean operationally? | [Resource interpretation](science/interpretation.md) |
| Which results and primitives are inherited? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |
| How are the finite identities reproduced? | [Verification](verification/README.md) |

The [LLM reading guide](llms.txt) maps questions to these sources.

## Learn the argument

The learning route uses Demkowicz-Dobrzański, Górecki and Guţă's [*Multi-parameter estimation beyond Quantum Fisher Information*](https://arxiv.org/abs/2001.11742v2) as its single educational anchor, shared with Calibrated Quantum Readout. Begin with the [source-to-project bridge](learning/ANCHOR.md), then follow the [30-milestone map](learning/MILESTONES.md): 10 background milestones and 20 narrative milestones. The [learning entrypoint](learning/README.md) gives focused routes through the construction, converse, growing-block theorem, streaming readout and fully counted comparison.

## Reproduce the checks

From the repository root:

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
```

The checks validate the sharp rank-two branch formulas and full information matrix, tensor derivatives, finite design moments and small-system measurement information, exact Schur coefficients through independent algebraic and permutation formulas, continuous-Haar information through 35-digit Laplace integrals, the three-row outcome probabilities at growing block sizes, the higher-rank Schur probabilities and Poisson crossover, and the complete eight-direction Fisher matrix of the streaming readout. The Fisher limits and strict Haar comparison follow from the proofs.

## Scope

These guarantees compare local Fisher information in regular tangents. The scalar theorems give exact limiting optima in their separated regimes. The streaming theorem gives a uniform constant for the near-pure full-rank qutrit model. Within-block memory resets at each boundary. Learned cross-block calibration, globally valid finite-sample estimation and imperfect operations need their own analyses.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
