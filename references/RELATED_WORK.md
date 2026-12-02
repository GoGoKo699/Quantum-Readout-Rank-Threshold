# Related work and attribution

The result concerns a state-independent readout that preserves a constant fraction of every regular local SLD-Fisher direction at rank two, together with an obstruction for every fixed finite eigenbasis-blind block at rank three. The [two-copy construction](../science/two-copy-readout.md) gives $`I_{\rm pair}\succeq J_{\rm pair}/12`$ using SWAP and finite projective 3-design readout in both branches. The [converse](../science/finite-block-obstruction.md) specifies the outcome spaces, spectral information available to the apparatus, and order of limits. The comparisons below distinguish local information from global reconstruction loss and coherent block size from working-memory size.

The [streaming result](../science/streaming-qutrit-readout.md) also preserves all local Fisher directions on a nearly pure rank-three qutrit when the block is sufficiently long. It combines two-stage parity flags with fixed qutrit designs and uses constant active workspace.

The [sharp rank-two result](../science/sharp-rank-two-readout.md) uses the symmetric tensor-square FI identity of [ZH18](#zh18), Eq. (5), and their symmetric/Slater measurement architecture. The full-rank two-copy trace bound and exact qubit symmetry in their Theorems 3 and 5 concern different tangent sets. Here the rank-two support itself can move. The exact wedge tangent calculation and the uniform weak occupied-to-kernel converse jointly determine the constant across arbitrary ambient dimensions at least three. [Gill–Massar](https://arxiv.org/abs/quant-ph/9902063) is the primary antecedent for the pure-state information budget, obtained here directly on the two wedge quadratures.

## Matched comparison

| Prior result | State family and objective | Measurement resource and dependence | Relation to the present result |
|---|---|---|---|
| [ZH18](#zh18), Theorems 2–4 | Exact universal Fisher symmetry for pure states and for qubits of every spectrum | Two-copy coherent POVMs with symmetric and Slater-determinant effects | Establishes the architecture and qubit advantage. The present extension is uniform over unknown rank-two supports in arbitrary dimension; the converse addresses every finite block and constant-factor efficiency. |
| [ZC26](#zc26), Definition 3 and Theorems 1–3 | Constant-factor SLD-Fisher recovery for pure states and a well-conditioned informative support | State-independent, single-copy projective 3-design | Supplies the randomized-readout framework. The present rank-two theorem removes the spectral conditioning; the rank-three converse covers all POVMs, beyond their selected single-copy counterexamples. |
| [PSW25](#psw25), Theorem 1.10 / Theorem 8.1 | Locally unbiased multiparameter estimation with smallest positive eigenvalue $`\alpha_r`$ | State-independent Keyl measurement; locally state-dependent estimator | The bound $`V_n\preceq(1+\delta)2J^{-1}/n`$ uses a sufficient collective size of order $`r/(\delta\alpha_r)`$. The present rank-two construction needs two copies independently of that spectral scale. |
| [NZ26](#nz26), Theorems 1.1–1.2 and Proposition 4.2 | Minimax trace-norm tomography of rank-at-most-$`r`$ states | At most $`t`$ jointly measured copies per round; nonadaptive upper and adaptive lower bounds | Optimal sample complexity $`\Theta[(dr/\varepsilon^2)\max\{1,r/\sqrt t\}]`$ is compatible with a failure of uniform local Fisher recovery. Their Fisher lower-bound family has uniform spectrum and moving support. |
| [ZWY07](#zwy07), Sec. III; [OW15](#ow15), Proposition 6.1 | Semi-unambiguous rank certification and optimal one-sided rank testing | Schur sectors with more rows than the null rank | Supplies the rank-certificate structure. The present converse reduces arbitrary-POVM singular Fisher information to these sectors. |
| [GardnerEtAl26](#gardneretal26), Proposition 2 and Table I | Weak incoherent-signal testing with unknown low-rank background | Global Schur sampling or persistent coherent memory | A related sensing motivation. Small working memory does not imply a bounded coherent block. |
| [BBCGLM26](#bbcglm26), Algorithm 2, Theorem 5 and Remark 6 | Prepare the antisymmetric state of an unknown mixed state's support | Streaming growth of one antisymmetric block with controlled SWAPs and $`O(r\log d)`$ qubits | Implies the same one-sided rank-testing order for qutrits. The present complete-record Fisher law uses two independently heralded wedge states and a separate design readout. |
| [BJPM26](#bjpm26), Algorithms 1–2 | Unitary Schur sampling of permutation-invariant qudit inputs | Random pairwise SWAP tests grow antisymmetric subsystems and retain the Schur representation state | Shares the symmetry primitive. The two-stage comparison estimates local populations without constructing the Young diagram. |

## What is inherited

### Collective symmetry readout

Zhu and Hayashi classify coherent two-copy POVMs whose effects are symmetric pure tensor powers or antisymmetric Slater determinants [ZH18](#zh18). Their qubit collective SIC is universally Fisher symmetric across the Bloch ball. Their Eq. (13) reads $`I^{(2)}=J`$, where $`J`$ is the **single-copy** QFI, so it retains one half of $`J_{\rm pair}=2J`$.

An unknown rank-two support in a larger Hilbert space has additional tangent directions: either occupied eigenvector can move into the kernel. The positive proof controls these directions together with spectral changes and rotations within the support. The known fixed-Hilbert-space qubit theorem does not directly supply that uniform control.

### Projective 3-designs

Zhou and Chen formulate near-optimality as $`I\succeq cJ`$ with a state-independent constant [ZC26](#zc26). The present proof uses third-moment control after the SWAP outcome is retained. Its contribution is the uniform rank-two analysis of the complete measurement, rather than a design construction. Their Sec. VII.2 establishes failure for specified single-copy Haar and Pauli readouts, whereas the converse here covers arbitrary fixed finite-copy POVMs.

For qubit registers, exact Clifford 3-designs are due independently to Webb and Zhu [Webb16](#webb16), [Zhu17](#zhu17). Clifford orbits of pure states provide projective 3-designs. Koenig and Smolin give exact uniform Clifford selection in $`O(n^3)`$ classical operations [KS14](#ks14), Sec. II.2; their Sec. I.1 describes the relation to polynomial circuit synthesis. Circuit-resource statements additionally use the implementation assumptions in the construction.

### Schur rank certificates

Zhang, Wang, and Ying give a semi-unambiguous rank measurement by Young-diagram row count [ZWY07](#zwy07), Eq. (17). O'Donnell and Wright prove optimality of rejecting diagrams with more than $`r`$ rows for one-sided rank-$`r`$ testing [OW15](#ow15), Proposition 6.1. In their Sec. 2.6, Proposition 2.23 gives the Schur probability formula and Remark 2.24 identifies it with the RSK shape of an iid eigenvalue-label word. Their Theorem 2.14 identifies the row count with the longest strictly decreasing subsequence. These are the source facts behind the exact coefficient calculation here.

The additional converse step shows that sectors already populated at the rank-two boundary contribute no leading $`1/p`$ Fisher information after averaging over the eigenbasis. Uniformity over trace-normalized positive effects covers continuous outcomes and nominal-spectrum-dependent designs. The surviving three-row contribution requires both weak eigenvalue directions. The rank-testing result alone does not establish this all-POVM Fisher reduction.

### Growing blocks and the rare spectral direction

For the qutrit spectrum $`(1-\eta-p,\eta,p)`$, the [growing-block result](../science/copy-width-crossover.md) determines the normalized Fisher information about $`p`$ when $`p/\eta\to0`$ and $`k\eta`$ stays finite. The three-row Schur bit and the random-word description remain inherited from rank testing [OW15](#ow15). The Taylor bound on the word probability and its derivative makes their coefficient usable along the simultaneous limit.

[Gardner et al.](#gardneretal26), Proposition 2, optimize the testing errors of invariant composite hypotheses. Averaging the testing effect over orientations preserves its inference task. Local Fisher information can change when the orientation label of a randomized apparatus is discarded. The present converse retains full records and bounds arbitrary POVMs through a fixed-number weak-qubit information bound before averaging over Poisson arrivals.

The [fixed-rank extension](../science/multiple-weak-levels.md) gives the whole limiting Fisher fraction when several background directions have order-one expected counts per block. The dominant and faster rays can be supplied in the converse, leaving a finite random count of inputs in the unrevealed subspace. The background populations enter individually through the rates of successive required arrivals. The one-sided rank test remains the attaining measurement. Its fixed testing-error optimum does not itself determine the all-record Fisher constant in this joint limit.

[Pelecanos, Spilecki and Wright](#psw25), Theorem 8.1, give a sufficient width governed by the smallest positive eigenvalue for a locally unbiased multiparameter covariance guarantee. Here $`p`$ sets the divergent quantum information, while $`\eta`$ sets the coherent width for retaining a specified fraction in this one direction. The [streaming construction](../science/streaming-qutrit-readout.md) gives a constant full-matrix fraction at width of order $`1/\eta`$ even when the weak eigenvalues are comparable. The Keyl covariance bound addresses a stronger near-factor-two target and a broader state model.

### Streaming antisymmetry and the complete Fisher record

[BBCGLM26](#bbcglm26) grows one antisymmetric block by testing its extension with a fresh copy. The failure branch keeps the existing block antisymmetric. Their Algorithm 2 reaches a size-three antisymmetric register with exponential confidence at copy cost of order the reciprocal smallest qutrit eigenvalue, and Remark 6 rules out reaching size three from rank-two inputs. This directly implies the one-sided fixed-rank test also seen in the two-stage parity construction. [BJPM26](#bjpm26) use pairwise SWAPs to implement general qudit unitary Schur sampling.

The streaming readout here uses disjoint first-stage pairs, encodes each negative branch, and compares successive encoded states. The independent first-stage flags and the conditional second-stage law yield an exact Fisher chain rule. A qutrit projective 2-design, realized with four mutually unbiased bases [WF89](#wf89), supplies the other local directions. The resulting matrix inequality and the quarter-sized scalar crossover for the comparison mode are the local-information claims.

The [dark-direction receiver](https://github.com/GoGoKo699/Quantum-Dark-Direction-Receiver/tree/e11e9b9dd0fc3cc134390eeacb2674115485b92f) also uses qutrit pair symmetry for the equal-population rank-two model. Its global loss assesses an absent ray. The present full-rank tangent treats that ray's rare population as a local parameter and controls the full Fisher matrix.

## Why the objectives and limits matter

**Local information and reconstruction error.** Trace distance gives a small absolute cost to a sufficiently small eigenvalue error, whereas the local SLD information for a rare population grows as $`1/p`$. Thus the bounded-block trace-norm rate of [NZ26](#nz26) does not imply the uniform Fisher guarantee studied here.

**Fixed and growing blocks.** The guarantee of [PSW25](#psw25) allows the block to grow as a spectral scale vanishes. The fixed-block converse uses iterated local limits. The growing-block theorem gives a matched simultaneous limit for the rare-eigenvalue direction when the two weak eigenvalues separate in scale.

**Block size and working memory.** The two-copy working memory in [GardnerEtAl26](#gardneretal26) can retain a coherent target through many interactions. Its size does not bound how many copies contribute coherently to the final measurement. Adaptive basis learning likewise changes the calibration available to the apparatus.

## Contribution and priority boundary

The contribution is the rank-two/rank-three boundary for uniform local information recovery, the [exact rank-three coherent-width crossover](../science/copy-width-crossover.md) for the separated rare-eigenvalue direction, the [exact Haar pair comparison](../science/haar-pair-readout.md) at a shrinking rank-two qutrit eigenvalue, and the [streaming full-tangent guarantee](../science/streaming-qutrit-readout.md). The symmetry measurements, designs, and rank certificates are inherited. The claim is neither exact Fisher symmetry nor optimality of the finite-design constant. The matched comparisons support these specific additions; they are not an exhaustive certification of publication priority.

## Calibration and the exact Haar comparison

[Calibrated Quantum Readout](https://github.com/GoGoKo699/Calibrated-Quantum-Readout) proves the sharp eigenbasis-calibrated single-copy fraction and owns the [paid-calibration analysis](https://github.com/GoGoKo699/Calibrated-Quantum-Readout/blob/67071bb77deb232a02d48968d7c52adfd817f367/science/paid-calibration.md). The present companion computes a specified continuous-Haar parity-pair readout on the full moving-support rank-two qutrit tangent. Exact branch formulas and phase covariance give four class coefficients. Their limits and Fatou's lemma establish a strict full-model fraction above $`1/4`$ for sufficiently small positive second eigenvalue, approaching $`1/4`$. This is distinct from the finite-design $`1/12`$ certificate and from the fixed-Hilbert-space qubit result of [ZH18](#zh18).

The opposing adaptive single-copy ceiling is a corollary of the support-rotation budget of [ZC26](#zc26), Theorem 4, Case 3, Eq. (76), and the classical adaptive Fisher chain rule, stated explicitly in [NZ26](#nz26), Section 4.3, Lemma 4.6. These ingredients are credited once; their application to complete pilot records is not a new budget theorem. Barndorff-Nielsen and Gill [BNG00](#bng00), Section 4, establish fixed-model two-stage adaptive attainability. It does not imply a calibration cost uniform over shrinking occupied eigenvalues.

The exact Haar formulas, their eventual strict full-matrix comparison and the complementary strong/weak calibration geometry give a matched resource account. A calibrated optimum, a conservative pair lower bound and a calibration MSE cannot determine a universal crossover law. The claims are local FI statements, not finite-sample risk dominance or an optimal two-copy constant. The comparison is not an exhaustive priority claim for every short corollary.

## References

The labels below match the keys in [references.bib](references.bib). The specified preprint versions fix the theorem and equation numbering used above.

### ZH18

Huangjun Zhu and Masahito Hayashi, **Universally Fisher-Symmetric Informationally Complete Measurements**, *Physical Review Letters* **120**, 030404 (2018). [Published article](https://doi.org/10.1103/PhysRevLett.120.030404); [arXiv:1709.06112v2](https://arxiv.org/abs/1709.06112v2); [full text](https://arxiv.org/html/1709.06112v2). Relevant: Theorems 2–4, Eqs. (9)–(14), and the supplemental discussion of limited collective measurements.

### ZC26

Sisi Zhou and Senrui Chen, **Randomized Measurements for Multiparameter Quantum Metrology**, *PRX Quantum* **7**, 010314 (2026). [Published article](https://doi.org/10.1103/s27y-gbrp); [arXiv:2502.03536v3](https://arxiv.org/abs/2502.03536v3); [full text](https://arxiv.org/html/2502.03536v3). Relevant: Definition 1, Definition 3, Theorems 1–3, Theorem 4, Case 3, Eq. (76), and Sec. VII.2.

### PSW25

Angelos Pelecanos, Jack Spilecki, and John Wright, **The debiased Keyl's algorithm: a new unbiased estimator for full state tomography**, arXiv:2510.07788v1 (2025). [Preprint](https://arxiv.org/abs/2510.07788v1); [full text](https://arxiv.org/html/2510.07788v1). Relevant: Theorem 1.10, restated as Theorem 8.1; Sec. 1.6 distinguishes the metrological statement from the tomography applications.

### NZ26

Ashwin Nayak and Xingyu Zhou, **Optimal Low-Rank Quantum State Tomography with Bounded-Sample Joint Measurements**, arXiv:2609.10514v2 (2026). [Preprint](https://arxiv.org/abs/2609.10514v2); [full text](https://arxiv.org/html/2609.10514v2). Relevant: Theorems 1.1–1.2, Proposition 4.2, Section 4.3, Lemma 4.6, and the adaptive protocol model.

### OW15

Ryan O'Donnell and John Wright, **Quantum Spectrum Testing**, in *Proceedings of the 47th Annual ACM Symposium on Theory of Computing*, pp. 529–538 (2015). [Published article](https://doi.org/10.1145/2746539.2746582); [arXiv:1501.05028v1](https://arxiv.org/abs/1501.05028v1); [full preprint](https://arxiv.org/html/1501.05028v1). Relevant preprint numbering: Theorem 2.14, Lemma 2.22, Proposition 2.23, Remark 2.24, and Proposition 6.1.

### ZWY07

Chi Zhang, Guoming Wang, and Mingsheng Ying, **Discrimination between pure states and mixed states**, *Physical Review A* **75**, 062306 (2007). [Published article](https://doi.org/10.1103/PhysRevA.75.062306); [arXiv:quant-ph/0611122v2](https://arxiv.org/abs/quant-ph/0611122v2); [full text](https://arxiv.org/html/quant-ph/0611122v2). Relevant: Sec. III, Eq. (17).

### Webb16

Zak Webb, **The Clifford group forms a unitary 3-design**, *Quantum Information and Computation* **16**(15–16), 1379–1400 (2016). [Published article](https://doi.org/10.26421/QIC16.15-16-8); [arXiv:1510.02769v3](https://arxiv.org/abs/1510.02769v3).

### Zhu17

Huangjun Zhu, **Multiqubit Clifford groups are unitary 3-designs**, *Physical Review A* **96**, 062336 (2017). [Published article](https://doi.org/10.1103/PhysRevA.96.062336); [arXiv:1510.02619v2](https://arxiv.org/abs/1510.02619v2). The cited preprint revision is dated January 2018; the journal publication is from December 2017.

### KS14

Robert Koenig and John A. Smolin, **How to efficiently select an arbitrary Clifford group element**, *Journal of Mathematical Physics* **55**, 122202 (2014). [Published article](https://doi.org/10.1063/1.4903507); [arXiv:1406.2170v1](https://arxiv.org/abs/1406.2170v1); [full text](https://arxiv.org/html/1406.2170v1). Relevant: Sec. I.1 for the representation and compilation connection; Sec. II.2 for efficient exact sampling.

### GardnerEtAl26

James W. Gardner, Federico Belliardo, Gideon Lee, Tuvia Gefen, and Liang Jiang, **Quantum superresolution and noise spectroscopy with quantum computing**, arXiv:2602.17862v1 (2026). [Preprint](https://arxiv.org/abs/2602.17862v1); [full text](https://arxiv.org/html/2602.17862v1). Relevant: Proposition 2, Table I, and the discussions of rank testing and constant working memory.

### BNG00

Ole E. Barndorff-Nielsen and Richard D. Gill, **Fisher information in quantum statistics**, *Journal of Physics A* **33**, 4481–4490 (2000). [Published article](https://doi.org/10.1088/0305-4470/33/24/306); [arXiv:quant-ph/9808009v4](https://arxiv.org/abs/quant-ph/9808009v4); [full text](https://arxiv.org/html/quant-ph/9808009v4). Relevant: Sections 2–4, especially two-stage adaptive attainability at a fixed statistical model.

### BBCGLM26

Adam Bene Watts, John Bostanci, Matthias C. Caro, Daniel Grier, Sihan Liu and Gaurav Mahajan, **Anti-symmetrization is cheap and useful**, arXiv:2610.06737v1 (2026). [Full text](https://arxiv.org/html/2610.06737v1). Relevant sections are §3, Algorithm 2, Theorem 5 and Remark 6.

### BJPM26

Shrigyan Brahmachari, David Jakab, Henry D. Pfister and Iman Marvian, **Unitary Schur Sampling of Qudits via Random SWAP Tests: Hunt for Antisymmetry**, arXiv:2610.02103v1 (2026). [Preprint](https://arxiv.org/abs/2610.02103v1). Relevant sections are the pairwise SWAP implementation and extraction of the largest antisymmetric subsystem.

### WF89

William K. Wootters and Brian D. Fields, **Optimal state-determination by mutually unbiased measurements**, *Annals of Physics* **191**, 363–381 (1989). [Published article](https://doi.org/10.1016/0003-4916(89)90322-9). The complete mutually unbiased family in dimension three supplies the fixed single-qutrit readout settings.

## Educational anchor

<a id="ddg20"></a>
**DDG20.** Rafał Demkowicz-Dobrzański, Wojciech Górecki and Mădălin Guţă, *Multi-parameter estimation beyond Quantum Fisher Information*, *Journal of Physics A* **53**, 363001 (2020). [Published article](https://doi.org/10.1088/1751-8121/ab8ef3); [arXiv:2001.11742v2](https://arxiv.org/abs/2001.11742v2); [full text](https://arxiv.org/html/2001.11742v2). The sole educational anchor supplies classical and SLD information, nuisance parameters, multiple-copy bounds and asymptotic applicability. The [bridge](../learning/ANCHOR.md) distinguishes these foundations from the rank-deficient and fixed-readout proofs supplied here.

## Additional geometric reference

<a id="sk20"></a>
**SK20.** Jasminder S. Sidhu and Pieter Kok, *A Geometric Perspective on Quantum Parameter Estimation*, AVS Quantum Science **2**, 014701 (2020), [DOI](https://doi.org/10.1116/1.5119961), [arXiv:1907.06628v2](https://arxiv.org/abs/1907.06628v2). This is an additional research reference for information geometry. DDG20 is the single educational anchor; no additional reading prerequisite is imposed.
