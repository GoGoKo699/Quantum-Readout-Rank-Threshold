# Learning the rank threshold

The single educational anchor is **Demkowicz-Dobrzański, Górecki and Guţă, *Multi-parameter estimation beyond quantum Fisher information* (2020), arXiv:2001.11742v2**. The [source bridge](ANCHOR.md) identifies the relevant sections, translates notation and develops concrete examples. The [30-milestone map](MILESTONES.md) connects those foundations to the rank classification, growing-width law, streaming receiver and fully counted comparison with learned calibration.

The organizing question is how much local sensitivity one fixed readout preserves without knowing the eigenbasis. Rank two admits a useful two-copy symmetry decomposition. Near the rank-three boundary, the rare eigenvalue forces a growing coherent block. A streaming receiver uses this width order for the full tangent while retaining a single encoded qutrit between pair tests. A separate exact Haar calculation compares two-copy readout against all classically adaptive single-copy strategies near a shrinking occupied eigenvalue.

## Connected reading routes

| Route | Reading sequence | Main connection |
|---|---|---|
| Foundations | [Source and notation](ANCHOR.md#the-selected-anchor), [probability paths](ANCHOR.md#a-local-path-and-its-classical-information), [copy budget](ANCHOR.md#one-apparatus-and-the-copy-budget), then [model](../science/model.md) | Connect scores, SLD information, nuisance parameters and the complete experiment. |
| Uniform rank-two construction | [Parity example](ANCHOR.md#worked-example-what-the-parity-flag-knows), [complete record](ANCHOR.md#why-the-complete-record-matters), then [sharp pair readout](../science/sharp-rank-two-readout.md) | See how the flag, pure wedge and tensor-square branch jointly cover the full tangent and why one quarter is sharp. |
| Rank-three obstruction | [Rank-three example](ANCHOR.md#a-rank-three-example-and-the-limit-order), [all-POVM converse](../science/finite-block-obstruction.md), then [exact coefficient](../science/singular-information.md) | Separate an achieved rare-event coefficient from its matching worst-basis upper bound. |
| Rank-three coherent width | [Worked block-width example](ANCHOR.md#worked-example-of-the-rank-three-block-width), then [matching width bounds](../science/copy-width-crossover.md) | Derive the limiting fraction from the three-row Schur test and the weak-copy Poisson count. |
| Several weak populations | [Extension of M21](MILESTONES.md#m21-the-weak-plane-converse-and-the-width-law), then [fixed-rank crossover](../science/multiple-weak-levels.md) | Compare the single weak-plane arrival with two successive arrivals at rank four. |
| Streaming rank-three receiver | [Nested parity example](ANCHOR.md#worked-example-of-two-successive-parity-tests), [M29](MILESTONES.md#m29-what-the-operational-conclusion-permits), then [full tangent proof](../science/streaming-qutrit-readout.md) | Count all flag outcomes, derive the determinant signal and locate the information about each tangent direction. |
| Paid calibration comparison | [Transcript accounting](ANCHOR.md#why-the-complete-record-matters), [exact Haar proof](../science/haar-pair-readout.md), then [sister calibration account](https://github.com/GoGoKo699/Calibrated-Quantum-Readout/blob/67071bb77deb232a02d48968d7c52adfd817f367/science/paid-calibration.md) | Compare full-record information, distinct eigenvector errors and the adaptive single-copy ceiling on one model. |

The map assigns M01–M10 to background/preliminaries and M11–M30 to narrative/innovation. The first phase builds the complete measurement problem. The second follows the positive construction, rank-three bounds and near-boundary comparison.

## Keep the resource and statistical scopes visible

Every pair attempt consumes two copies and retains the parity flag, random setting and outcome. The finite Clifford apparatus guarantees one twelfth of the pair QFI. Tensor-square and Slater-basis readout gives the sharp uniform quarter, and finite mixtures of complete wedge bases approach it. The full-pair Haar calculation gives a separate near-boundary comparison.

The fixed-block rare-eigenvalue coefficient takes an iterated limit. The scalar coherent-width theorem takes $`p/\eta\to0`$ and $`k\eta\to a`$ together as $`\eta\downarrow0`$. The streaming proof gives a finite-block guarantee over the full eight-direction near-pure qutrit tangent when $`k\ge8/\eta`$. The Haar comparison concerns the full rank-two tangent at each positive weak eigenvalue. These are local FI statements. The [model](../science/model.md), [interpretation](../science/interpretation.md) and [verification guide](../verification/README.md) give their precise scope and reproduction routes.
