# Peer Review Report

## Manuscript Information
- **Title**: Dual-Pooling Channel Attention for Few-Shot Industrial Surface Defect Classification
- **Manuscript ID**: N/A (pre-submission)
- **Review Date**: 2026-08-20
- **Review Round**: Round 1

---

## Reviewer Information

### Reviewer Role
Peer Reviewer 1 (Methodology)

### Reviewer Identity
ML methodology researcher specializing in experimental design, statistical inference, and reproducibility of deep-learning benchmark studies.

### Review Focus
Is the experimental design able to support the claims? Are statistical conclusions valid? Is the study reproducible from the paper alone?

---

## Overall Assessment

### Recommendation
- [x] **Major Revision**

### Confidence Score
4

### Summary Assessment
The protocol is fundamentally sound: one backbone, fixed per-seed 20% validation splits, per-class training budgets (20/50/100/229), three seeds at the two few-shot budgets, identical hyperparameters across variants, and an honest footnote about one unreproducible run. The central problem is that the experiments do not isolate the proposed design. The module differs from SE by adding both a max-pooled branch and a second MLP (+43,960 parameters), and from CBAM by both using independent MLPs and removing the spatial branch. The claim that "max-pooled statistics provide a complementary training signal" is therefore confounded with model capacity. Additionally, statistical reporting stops at mean +/- std over three seeds: no paired tests, no confidence intervals, and the abstract's headline rests on n=3. Finally, the paper omits the training augmentation pipeline entirely (the code applies RandomResizedCrop and horizontal flip), which is a decisive detail in few-shot regimes and a reproducibility failure as written. These are all repairable with modest effort; with them, the paper's quantitative story can be stated precisely.

---

## Strengths

### S1: Controlled comparison protocol
All variants share the same SGD settings, cosine schedule, epoch count, and per-seed splits; no per-method tuning is evident, which protects the comparison.
**Evidence Anchor**: `text: Protocol "We train with SGD (learning rate 0.05, momentum 0.9, weight decay 5e-4) and a cosine annealing schedule over 60 epochs"`

### S2: Transparent anomaly handling
The CBAM N=50 seed-1 collapse (21.11%) is disclosed in a footnote with the rerun result, rather than silently replaced.
**Evidence Anchor**: `text: Protocol footnote "We report the rerun and attribute the first attempt to a non-deterministic hardware failure"`

### S3: Honest hedging at N=50
The manuscript explicitly states the N=50 advantage is within one standard deviation and that the claim rests on N=20 and the trend.
**Evidence Anchor**: `text: Results "the quantitative claim rests primarily on the N=20 result, its consistency across seeds, and the monotonic trend"`

---

## Weaknesses

### W1: No ablation isolates the proposed design (confounded with capacity)
**Problem**: Improved vs SE changes two factors (max branch + independent MLP, +43,960 params); improved vs CBAM changes two factors (independent MLPs + removal of spatial branch). The paper's mechanism story ("max-pooled statistics... complement") cannot be attributed to any single factor. The +1.85 pp at N=20 is equally consistent with "more parameters help under low data".
**Evidence Anchor**: `absence: Method - expected ablations isolating max pooling, MLP sharing, and parameter count; checked Method, Experiments, Limitations`
**Why it matters**: This is the paper's core claim. Without a parameter-matched control, the headline could be re-explained by capacity alone, which a reviewer will catch.
**Suggestion**: Add three cheap ablations at N=20 and N=50 (3 seeds): (i) SE with max pooling (MaxOnly, same parameter scale), (ii) dual pooling with shared MLP (CBAM channel branch without spatial attention), (iii) SE with doubled hidden width (parameter-matched to improved). Present as a new table; if the max-branch/shared-MLP variants underperform improved, the claim is rescued.
**Severity**: Major
**Confidence**: 4 (core expertise: experimental design)

### W2: Statistical support is under-reported
**Problem**: Means and standard deviations over three seeds are reported, but no paired test, effect size, or confidence interval is given. The headline "wins on all three seeds" presentation invites over-reading: 3 wins out of 3 has binomial probability 0.125 under a fair coin.
**Evidence Anchor**: `table: Table 2 - N=20 per-seed rows (s0/s1/s2)`
**Why it matters**: The abstract's quantitative claim needs a defensible statistical statement; without one, the paper is vulnerable to "not significant" dismissal.
**Suggestion**: The honest inference situation with n=3 must be stated. A distribution-free paired permutation test over three differences has minimum one-sided p = 1/8 = 0.125, so conventional significance (p < 0.05) is unreachable at this sample size; a paired t-test would reach p ~ 0.003 (t ~ 19.2, df=2) for improved vs SE at N=20 only under a normality assumption on three differences that cannot be verified. Either (a) extend N=20/N=50 to at least 10 seeds (each run is ~2-3 minutes on a free GPU; total ~1-2 hours) and report means +/- std plus a bootstrap CI of the improved-vs-SE gap, or (b) explicitly label the headline as descriptive directional evidence ("consistent across all three seeds") and report the CI without significance-adjacent wording.
**Severity**: Major
**Confidence**: 4

### W3: Training augmentation is not reported
**Problem**: The paper describes resizing inputs but never states the training-time augmentation. The code applies RandomResizedCrop(scale 0.8-1.0), RandomHorizontalFlip, and ImageNet normalization; few-shot accuracy is highly sensitive to these choices.
**Evidence Anchor**: `absence: Experiments/Protocol - expected augmentation description; checked Protocol, Method, Data availability`
**Why it matters**: Without this, the experiments are not reproducible and the few-shot numbers are not interpretable relative to other studies.
**Suggestion**: Add one sentence to Protocol: e.g., "Training applies RandomResizedCrop (scale 0.8-1.0), random horizontal flip, and ImageNet-style normalization; validation uses resize+center crop."
**Severity**: Major
**Confidence**: 4

### W4: Split details are incomplete (and N=229 needs explanation)
**Problem**: The paper says a 20% validation set is split off per seed, but does not state that the split is unstratified, that per-class validation counts therefore vary (60 +/- a few), or why the full-data budget is 229 rather than 240 (the remaining pool varies per seed and class; the smallest per-class pool is 229 in the reported configuration).
**Evidence Anchor**: `absence: Experiments/Protocol - expected split stratification and per-class count details; checked Protocol`
**Why it matters**: An unstratified 20% split is a defensible choice, but reviewers need to know it; the 229 number otherwise looks arbitrary.
**Suggestion**: State "the 20% split is random and not stratified; per-class validation counts are approximately 60 (varying by seed)" and add one clause explaining the 229 budget derivation.
**Severity**: Minor
**Confidence**: 4

### W5: Environment and measurement tools unreported
**Problem**: No PyTorch/CUDA versions, no mention that FLOPs were measured with thop, no statement that CUDA non-determinism is present (relevant to the anomaly footnote).
**Evidence Anchor**: `absence: Experiments/Protocol - expected environment and FLOPs measurement tooling; checked Protocol, Results`
**Why it matters**: The "non-deterministic hardware failure" footnote is more credible if the environment and non-determinism sources are documented.
**Suggestion**: Add a sentence with software versions and note that thop was used for FLOPs.
**Severity**: Minor
**Confidence**: 4

### W6: Complexity claim about CBAM is inaccurate for parameters
**Problem**: The text says "Compared with CBAM it is lighter because no spatial branch is used." In parameters this is false: the proposed module (two MLPs) has ~+43.9k parameters over CBAM (one shared MLP + a 7x7 convolution, ~+98 params). It is lighter only in FLOPs, and marginally.
**Evidence Anchor**: `text: Complexity "Compared with CBAM it is lighter because no spatial branch is used"`
**Why it matters**: A false complexity claim undermines reviewer confidence in the numbers section.
**Suggestion**: Reword: "Compared with CBAM, the module adds ~43.9k parameters (the second MLP outweighs the 98-parameter spatial convolution) but slightly lower FLOPs, because the spatial branch operates on high-resolution feature maps."
**Severity**: Minor
**Confidence**: 4 (verifiable from the code and Table 3)

### W7: Table 3 rounding and head-mixing in the complexity column
**Problem**: Table 3 prints SE and CBAM parameters as 11.23M, but 11.2236M and 11.2238M round to 11.22M; the rows also mix models with a 10-class head (CIFAR-10) and a 6-class head (NEU), which differ by ~2k parameters in the final layer, without stating this.
**Evidence Anchor**: `table: Table 3 - Params column (SE/CBAM 11.23M)`
**Why it matters**: A reviewer who recomputes the deltas will find inconsistent rounding and an unexplained head difference.
**Suggestion**: Print SE/CBAM as 11.22M and add a note that params/FLOPs are measured on the 6-class NEU head; state that the CIFAR-10 row uses a 10-class head.
**Severity**: Minor
**Confidence**: 4

### W8: Best-model selection rule and anomaly policy are not stated
**Problem**: The paper never states that reported validation accuracy is the best over 60 epochs (best.pt), and the CBAM N=50 seed-1 collapse is excluded via a policy defined after the fact ("flag the anomaly for full transparency").
**Evidence Anchor**: `absence: Experiments/Protocol - expected model-selection rule and pre-defined anomaly policy; checked Protocol, Results`
**Why it matters**: With GPU nondeterminism (the same seed produced 21.11% then 97.78%), readers need to know the selection rule and how outliers are handled before the runs happen.
**Suggestion**: State "we report the best validation accuracy across 60 epochs" and add one sentence: "runs that collapse to near-constant predictions are flagged and rerun; both values are reported in the code release."
**Severity**: Minor
**Confidence**: 4

### W9: No per-class results
**Problem**: NEU classes differ strongly in difficulty (crazing and rolled-in-scale are the hard classes), but only aggregate accuracy is reported; no per-class table or confusion matrix shows where the max branch helps.
**Evidence Anchor**: `absence: Experiments/Results - expected per-class accuracy or confusion matrix; checked Results, Tables 1-2`
**Why it matters**: Per-class analysis would both strengthen the mechanism story (e.g., max pooling may help texture-type defects most) and let readers judge whether the gain is concentrated or broad.
**Suggestion**: Add a per-class accuracy table (or confusion matrix) for N=20; cheap to compute from the released checkpoints.
**Severity**: Minor
**Confidence**: 3

---

## Questions for Authors

1. Which augmentation transforms are applied at train and validation time, exactly?
2. Can the four ablations (MaxOnly, shared-MLP dual, param-matched SE, improved) be run at N=20 and N=50 within the current compute budget?
3. Would you report the paired-test p-values as suggested, or do you prefer a different inference approach given n=3?

---

## Minor Issues

### Language / Grammar
- None blocking.

### Citation Format
- None.

### Figures and Tables
- Figure 3 (the headline curve) is numbered after Figures 1-2 in source order; consider ordering so the main result figure is first.
- Table 2 uses resizebox; acceptable but check readability when printed.

### Layout
- None.

---

## Dimension Scores

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 60 | Adequate | Evaluation lens is fresh; design claim unisolated |
| Methodological Rigor (25%) | 58 | Weak | Missing ablations and inference; augmentation omitted |
| Evidence Sufficiency (25%) | 62 | Adequate | Honest but thin (3 seeds, 1 backbone, 1 dataset) |
| Argument Coherence (15%) | 75 | Strong | Clear protocol-to-conclusion chain |
| Writing Quality (15%) | 76 | Strong | Clean and precise |
| **Weighted Average** | **64.7** | **Major Revision** | |
