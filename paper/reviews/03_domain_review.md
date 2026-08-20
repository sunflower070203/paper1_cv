# Peer Review Report

## Manuscript Information
- **Title**: Dual-Pooling Channel Attention for Few-Shot Industrial Surface Defect Classification
- **Manuscript ID**: N/A (pre-submission)
- **Review Date**: 2026-08-20
- **Review Round**: Round 1

---

## Reviewer Information

### Reviewer Role
Peer Reviewer 2 (Domain)

### Reviewer Identity
Researcher in industrial surface inspection and few-shot defect classification; familiar with the NEU benchmark, ODNet, MVREC, and the detection-focused NEU-DET line of work.

### Review Focus
Is the literature positioned correctly? Is NEU used appropriately? Is the contribution meaningful to the industrial-defect community?

---

## Overall Assessment

### Recommendation
- [x] **Major Revision**

### Confidence Score
4

### Summary Assessment
The domain framing is appropriate: NEU is the standard public benchmark, the paper correctly cites Song & Yan (2013) and the recent few-shot defect works ODNet and MVREC, and the sample figure uses real, unmodified NEU images with documented provenance. The data-budget perspective is genuinely useful for practitioners who must deploy with tens of labels per class. The weaknesses are: (1) the paper does not position its numbers against any published few-shot NEU accuracy, even roughly, so the reader cannot judge whether +1.85 pp over an in-house SE baseline is competitive with the state of the art; (2) external validity rests on a single backbone and a single (relatively easy) benchmark, acknowledged but not addressed; (3) the industrial motivation mentions deployment but no runtime/latency is reported. These are addressable without changing the core experiment.

---

## Strengths

### S1: Correct and current benchmark choice
NEU with six classes x 300 images is the community standard, and the paper is explicit about saturation at full data.
**Evidence Anchor**: `dataset: NEU - six classes, 300 images each; results saturate near 99.4% at N=229`

### S2: Situated against recent few-shot defect work
ODNet and MVREC are cited in Related Work and the paper distinguishes its "train from scratch under budgets" setting from episodic few-shot meta-learning.
**Evidence Anchor**: `text: Related Work "ODNet uses orthogonal decomposition for few-shot strip steel defect classification"`

### S3: Image provenance discipline
The NEU sample figure is generated from unmodified original images with a deterministic selection rule and source checksum recorded in the code release.
**Evidence Anchor**: `figure: Fig 2 - caption states "original, unmodified samples"; provenance in make_montage.py`

---

## Weaknesses

### W1: No positioning against published few-shot NEU results
**Problem**: ODNet and MVREC both report few-shot accuracy on strip-steel defect data; the Experiments section compares only four in-house variants and never mentions what published methods achieve, even as a caveated reference point.
**Evidence Anchor**: `absence: Experiments/Results - expected comparison or positioning vs published few-shot NEU numbers; checked Results, Related Work`
**Why it matters**: Without any external reference, the reader cannot tell whether the proposed module is state-of-the-art, mid-pack, or below existing few-shot frameworks; the contribution claim floats.
**Suggestion**: Add a positioning paragraph or table with published NEU few-shot accuracies, clearly stating protocol differences (backbone, split, augmentation, episodic vs non-episodic). If numbers are not directly comparable, say so and explain why the in-house comparison is the controlled one.
**Severity**: Major
**Confidence**: 4

### W2: External validity rests on one backbone and one dataset
**Problem**: ResNet-18 on NEU only. The paper acknowledges this in Limitations, but for the domain community the claim "practical choice for few-shot industrial defect classification" is stronger than the evidence.
**Evidence Anchor**: `text: Conclusion "make the module a practical choice for few-shot industrial defect classification"`
**Why it matters**: NEU is small and relatively easy; reviewers familiar with the benchmark will discount single-dataset results.
**Suggestion**: Either add a second small industrial dataset (e.g., another surface-defect set) or a second lightweight backbone (MobileNetV3-small / ShuffleNetV2 are already in the codebase and cheap), or narrow the conclusion to "warrants further evaluation on additional benchmarks".
**Severity**: Major
**Confidence**: 4

### W3: "Few-shot" terminology stretched at N=100/229
**Problem**: The paper uses "few-shot" for budgets up to 229 images per class, which is near the full training set; episodic few-shot literature typically means 1-20 shots.
**Evidence Anchor**: `text: Introduction "under per-class training budgets of 20, 50, 100 and 229 images"`
**Why it matters**: Terminology overreach invites nitpicking and can confuse the positioning against ODNet/MVREC.
**Suggestion**: Use "small-sample / data-scarce" for the whole range, or explicitly define "few-shot (20-50 per class)" vs "small-budget (100-229)".
**Severity**: Minor
**Confidence**: 3

### W4: No runtime/latency despite deployment motivation
**Problem**: The introduction motivates real production-line inspection, and the recent ODNet work emphasizes real-time performance, but no inference latency or throughput is reported for any variant.
**Evidence Anchor**: `absence: Experiments - expected latency/throughput given deployment motivation; checked Results, Discussion`
**Why it matters**: The "practical choice" claim for industrial use needs at least a rough runtime figure.
**Suggestion**: Add a one-line latency table (e.g., ms/image on a GPU or CPU) measured with the released code.
**Severity**: Minor
**Confidence**: 3

### W5: NEU data source/version not specified
**Problem**: The Data availability section names NEU generically; the training images came from a specific mirror/version (the same one used for the figure, with a recorded SHA-256), but the paper does not say which.
**Evidence Anchor**: `absence: Data availability - expected NEU source/version; checked Data availability section`
**Why it matters**: Mirror versions can differ in naming and pre-processing; reproducibility needs the exact source.
**Suggestion**: State the official source (or the named mirror with checksum) used for both training and the sample figure.
**Severity**: Minor
**Confidence**: 4

### W6: Recent small-sample channel-attention literature is missing
**Problem**: Related Work's newest attention reference is ECA-Net (2020); the paper's gap claim ("to our knowledge, not been systematically studied") is not qualified against recent work on channel attention under few-shot/small-sample conditions (e.g., task-oriented channel attention for fine-grained few-shot classification, TPAMI 2024, DOI 10.1109/TPAMI.2024.3504537; DSE-ResNet, 2025), nor against applied dual-pooling/dual-branch attention variants.
**Evidence Anchor**: `absence: Related Work - expected recent small-sample channel-attention works; checked Related Work subsections and reference list (11 entries, newest attention ref 2020)`
**Why it matters**: An unqualified "to our knowledge" claim is a standard reviewer target; the literature gap weakens the positioning.
**Suggestion**: Verify and add 2-3 recent small-sample channel-attention references (do not cite without checking publisher pages), and qualify the claim to "none of these systematically varies the per-class training budget on industrial defect data".
**Severity**: Major
**Confidence**: 4

---

## Questions for Authors

1. How do your N=20/N=50 accuracies compare with published few-shot NEU results (ODNet/MVREC), under stated protocol caveats?
2. Would you consider reporting a second backbone or dataset before submission, given NEU's saturation?
3. Which exact NEU source/version was used for training and for the figure?

---

## Minor Issues

### Language / Grammar
- None blocking.

### Citation Format
- All 11 references appear verified and correctly formatted.

### Figures and Tables
- The sample figure is good; consider labeling each tile with its class name inside the figure for readability.

### Layout
- None.

---

## Dimension Scores

| Dimension | Score (0-100) | Descriptor | Notes |
|-----------|--------------|------------|-------|
| Originality (20%) | 62 | Adequate | Data-budget lens is useful; module claim unisolated |
| Methodological Rigor (25%) | 60 | Adequate | Sound protocol; single dataset/backbone |
| Evidence Sufficiency (25%) | 58 | Weak | No external positioning; thin seeds |
| Argument Coherence (15%) | 74 | Strong | Clear domain narrative |
| Writing Quality (15%) | 74 | Strong | Readable, correct terminology mostly |
| Literature Integration (optional) | 68 | Adequate | ODNet/MVREC present; missing external numbers |
| Significance & Impact (optional) | 62 | Adequate | Relevant but deployment evidence absent |
| **Weighted Average** | **64.1** | **Major Revision** | |
