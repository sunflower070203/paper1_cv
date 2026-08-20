# Editorial Decision

> Reconciliation note (2026-08-20): an earlier consolidated round-1 panel report was
> generated in the same session and is archived at
> `paper/reviews/archive/round1_panel_parent_v1.md`. This package supersedes it and
> folds in its unique findings: the permutation-test limitation at n=3, Table 3
> rounding/head-mixing, the missing recent small-sample channel-attention literature,
> the post-hoc anomaly policy, the model-selection rule, per-class analysis, and the
> "Few-Shot" title terminology. Both panels independently reached **Major Revision**.

## Manuscript Information
- **Title**: Dual-Pooling Channel Attention for Few-Shot Industrial Surface Defect Classification
- **Manuscript ID**: N/A (pre-submission simulation)
- **Decision Date**: 2026-08-20
- **Review Round**: Round 1

## Review Panel Provenance

All five reviewer personas ran on a single model family. Persona diversity is not model diversity -- blind spots may be correlated across reviewers.

---

## Decision

### Major Revision

The manuscript has a coherent, honest, and appropriately scoped story for Pattern Recognition Letters, but the core design claim is not yet isolated from model capacity, the statistical basis is thin, and reproducibility details (augmentation, environment, data source) are missing. All blocking issues are repairable with modest, low-cost experiments and reporting changes; none is fatal.

---

## Blocking Issues

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---|---|---|---|---|
| B1 | Design claim confounded with parameter count (no ablations isolating max pooling / MLP sharing / capacity) | DA C1, R1 W1, EIC W1 | `absence: Method - expected ablations; checked Method, Experiments, Limitations` | R1 |
| B2 | Headline statistical support rests on 3 seeds with no paired test / CIs; "wins on all seeds" framing over-reads | DA C2, R1 W2 | `table: Table 2 - N=20 per-seed rows` | R2 |
| B3 | Training augmentation, split details, environment, and FLOPs tooling unreported; experiment not reproducible from the paper | R1 W3/W4/W5, DA M3 | `absence: Experiments/Protocol - expected augmentation description; checked Protocol, Method` | R3 |

Additional blocking-adjacent items merged from the archived parent panel and assigned
below: model-selection rule and a-priori anomaly policy (R3), recent literature gap
(R7/S6), Table 3 rounding (S9), per-class results (S8), title terminology (S7),
monotonicity wording (S10).

---

## Reviewer Summary

| Reviewer | Role | Recommendation | Confidence |
|---|---|---|---|
| EIC | Journal-Fit Reviewer | Major Revision | 4 |
| R1 | Methodology | Major Revision | 4 |
| R2 | Domain | Major Revision | 4 |
| R3 | Perspective | Minor Revision | 3 |
| DA | Devil's Advocate | CRITICAL x2 (blocks Accept) | 4 |

---

## Consensus Analysis

### Points of Agreement (Consensus)

**[CONSENSUS-4]** (all five seats):
1. The manuscript is honest and well structured; the data-scarcity evaluation angle and the explicit CIFAR-10 negative control are genuine strengths (EIC S1, R3 S1/S3, DA Observation).
2. The proposed design is not isolated by ablations; the N=20 advantage could be a capacity effect (EIC W1, R1 W1, DA C1).
3. The three-seed evidence base needs a statistical statement (EIC W2, R1 W2, DA C2).
4. Reproducibility gaps -- augmentation, split details, data source/URL -- must be fixed (EIC W3, R1 W3/W4/W5, R2 W5, DA M3/m1).

### Points of Disagreement

**Disagreement 1: Severity of the missing ablation**
- **R1 view**: Major, repairable; the module as a whole is still shown better at N=20.
- **DA view**: CRITICAL; until a parameter-matched control exists, the mechanism story is unfalsified and the paper's headline could be re-explained by capacity.
- **R3 view**: Minor; softening the mechanism language suffices if ablations cannot be run.
- **Editor's Resolution**: Treated as the top blocking issue (B1). Rationale: the fix is cheap (a few hours of free GPU), so there is no reason to accept the weaker alternative of merely softening the claim; and per DA-CRITICAL rules, the issue must be visibly adjudicated rather than bypassed.

**Disagreement 2: Whether external comparison (published NEU few-shot numbers) is required**
- **R2 view**: Major; without positioning, the contribution claim floats.
- **R1/EIC view**: Not blocking for the controlled in-house comparison, but desirable.
- **Editor's Resolution**: Required as a positioning paragraph (R7), not as a re-run; protocol differences can be caveated.

---

## Decision Rationale

The panel unanimously values the paper's honesty and its data-scarcity framing, and none of the five seats recommends Reject: the story fits PRL's scope, the protocol is controlled, and the negative controls are reported rather than hidden. The decision is Major Revision because three distinct blocking issues currently prevent acceptance. First, the central design claim ("dual-pooling with independent MLPs helps under scarcity") is confounded with a +43.9k-parameter increase over SE and with two simultaneous changes versus CBAM; no ablation isolates the mechanism, and the Devil's Advocate's parameter-confound argument (C1) is validated by the absence of any matched control in Method/Experiments. Second, the abstract's headline rests on three seeds without a significance test, and the "wins on all three seeds" framing invites over-reading; a paired test over the available seeds is trivial to compute and report. Third, the paper as written is not reproducible: training augmentation is not described, the split details and the 229-image budget derivation are unexplained, and the Data availability section lacks the repository and dataset source. These issues are repairable without new infrastructure: the ablation set is small and cheap, the statistics are already computable from the reported per-seed numbers, and the reporting gaps are text-level. A Minor Revision would be premature because the mechanism claim, if left unisolated, would likely draw the same objection from the actual reviewers. The manuscript should be re-reviewed after revision.

---

## Required Revisions (Must Fix)

| Ref | Revision item | Severity | Evidence anchor | Source | Obligation | Cost scope |
|---|---|---|---|---|---|---|
| R1 | Run ablations isolating the design (MaxOnly, shared-MLP dual, parameter-matched SE) at N=20 and N=50, 3 seeds; new table | critical | `absence: Method - expected ablations; checked Method, Experiments, Limitations` | DA C1 / R1 W1 | must_fix | re-analysis + new runs (hours of free GPU) |
| R2 | Add paired significance tests and CIs over seeds; align claims (N=20 significant, N=50 not) | major | `table: Table 2 - N=20 per-seed rows` | DA C2 / R1 W2 | must_fix | re-analysis of existing numbers |
| R3 | Report augmentation, split details, N=229 derivation, environment versions, FLOPs tool | major | `absence: Experiments/Protocol - expected augmentation description; checked Protocol, Method` | R1 W3/W4/W5 | must_fix | text |
| R4 | Data availability: add repo URL, exact NEU source/version, CIFAR source | major | `absence: Data availability - expected repository URL; checked Data availability` | EIC W3 / R2 W5 / DA m1 | must_fix | text |
| R5 | Fix complexity claim: params higher than CBAM, FLOPs slightly lower | major | `text: Complexity "Compared with CBAM it is lighter because no spatial branch is used"` | R1 W6 / DA m2 | must_fix | text |
| R6 | Soften mechanism claims to hypothesis language, or add attribution visualization (Grad-CAM) using released checkpoints | major | `text: Method "max-pooled statistics preserve the strongest, most defect-specific responses"` | R3 W1 / DA M1 | must_fix | text, or optional new figure |
| R7 | Add positioning vs published few-shot NEU accuracy (ODNet/MVREC) with protocol caveats | major | `absence: Experiments/Results - expected published-baseline positioning; checked Results, Related Work` | R2 W1 | must_fix | text (literature numbers already collected) |

### Required Item Details

**R1: Ablations isolating the design**
- **Problem**: The proposed module differs from SE by max branch + extra MLP (+43.9k params) and from CBAM by independent MLPs + no spatial branch; no experiment attributes the N=20 gain to the design rather than capacity.
- **Source**: DA C1; R1 W1.
- **Requirement**: Run at N=20 and N=50 (3 seeds each): (i) SE with max pooling (MaxOnly), (ii) dual pooling with shared MLP (CBAM channel branch, no spatial), (iii) SE with doubled hidden width (parameter-matched), (iv) proposed module. Present as a new table with the existing variants.
- **Acceptance criteria**: A table exists with all four variants at both budgets, and the text states whether improved significantly exceeds both MaxOnly and the parameter-matched SE.

**R2: Statistical analysis**
- **Problem**: No paired tests or CIs; 3/3 seed wins presented without probability context.
- **Source**: DA C2; R1 W2.
- **Requirement**: State the inference situation honestly and pick one path: (a) extend N=20/N=50 to at least 10 seeds (~2-3 min/run on a free GPU) and report means +/- std plus bootstrap CIs of the improved-vs-SE gap; or (b) explicitly label all quantitative claims as descriptive directional evidence ("consistent across all three seeds") with CIs and no significance-adjacent wording. If a paired t-test is reported (p ~ 0.003 at N=20), its normality assumption on three differences must be disclosed, and the distribution-free permutation minimum (one-sided p = 1/8) must be acknowledged.
- **Acceptance criteria**: Every claim about the +1.85 pp gap is accompanied by its uncertainty or explicitly scoped as descriptive; no wording implies significance that the chosen analysis cannot support.

**R3: Protocol and reproducibility reporting**
- **Problem**: Augmentation, split stratification, N=229 derivation, environment, FLOPs tooling omitted.
- **Source**: R1 W3/W4/W5.
- **Requirement**: Add one Protocol paragraph: exact train/val transforms, random non-stratified 20% split with ~60/class val counts, derivation of 229 (min per-class pool under the unstratified split), PyTorch/CUDA versions, thop for FLOPs, the best-over-epochs selection rule (best.pt), and a pre-defined anomaly policy (collapse detection + rerun, both values reported).
- **Acceptance criteria**: A reader can reproduce the pipeline from the paper without opening the code.

**R4: Data availability links**
- **Problem**: No URLs or dataset version.
- **Source**: EIC W3; R2 W5.
- **Requirement**: Add github.com/sunflower070203/paper1_cv, the exact NEU source (official or named mirror + checksum), CIFAR-10 via torchvision.
- **Acceptance criteria**: All three sources are named with URLs/versions.

**R5: Complexity claim correction**
- **Problem**: "lighter than CBAM" is false for parameters.
- **Source**: R1 W6.
- **Requirement**: Reword to state params +43.9k vs CBAM, FLOPs slightly lower.
- **Acceptance criteria**: Sentence is accurate for both params and FLOPs per Table 3.

**R6: Mechanism claim alignment**
- **Problem**: Mechanism asserted without evidence.
- **Source**: R3 W1; DA M1.
- **Requirement**: Change to hypothesis phrasing; optionally add Grad-CAM/attention-weight figure from existing best.pt checkpoints.
- **Acceptance criteria**: No sentence in Abstract/Intro/Method/Conclusion asserts the mechanism as demonstrated fact unless evidence is shown.

**R7: Positioning against published few-shot NEU numbers**
- **Problem**: No external reference point.
- **Source**: R2 W1.
- **Requirement**: Add a paragraph/table with ODNet/MVREC few-shot NEU accuracies and explicit protocol caveats.
- **Acceptance criteria**: Reader can situate the reported accuracies against published methods.

---

## Suggested Revisions (Should Fix)

| Ref | Revision item | Severity | Source | Obligation |
|---|---|---|---|---|
| S1 | Length control: move per-seed table to supplementary or merge into Table 1; tighten Introduction; target ~5-7 pages in the journal's 3p template | minor | EIC W4 | should_fix |
| S2 | Add a second backbone (MobileNetV3-small / ShuffleNetV2 already in codebase) or a second small industrial dataset at N=20 | minor | EIC W2, R2 W2 | consider |
| S3 | Add inference latency/throughput line (deployment motivation) | minor | R2 W4 | consider |
| S4 | Renumber figures so the data-budget curve is Figure 1; add class labels inside NEU sample tiles | minor | R1, R3 minor notes | consider |
| S5 | Increase seeds from 3 to 5 for N=20/N=50 if compute allows | minor | R1 W2 | consider |
| S6 | Verify and add recent small-sample channel-attention works (e.g., task-oriented channel attention TPAMI 2024; DSE-ResNet 2025); qualify the "to our knowledge" claim | minor | R2 W6 | should_fix |
| S7 | Retitle "Few-Shot" to "Data-Scarce"/"Small-Sample" (or define the distinction in the first paragraph) to avoid episodic-few-shot conflation | minor | EIC W3 (archived panel), R2 W3 | consider |
| S8 | Add per-class accuracy or confusion matrix for N=20 | minor | R1 W9 | consider |
| S9 | Fix Table 3 rounding (SE/CBAM 11.22M) and state the classification-head difference between CIFAR and NEU rows | minor | R1 W7 | should_fix |
| S10 | Soften "narrows monotonically" and the closing recommendation to match single-seed endpoints | minor | DA M5, archived-panel DA M2/M3 | should_fix |

---

## Revision Roadmap

### Source-traceability checklist

- [ ] R1 -- must_fix: run ablations (MaxOnly, shared-MLP dual, parameter-matched SE, improved) at N=20/N=50 x 3 seeds; new table
- [ ] R2 -- must_fix: paired significance tests + CIs; align abstract wording
- [ ] R3 -- must_fix: report augmentation, split details, N=229 derivation, environment, FLOPs tool
- [ ] R4 -- must_fix: add repo URL + exact data sources
- [ ] R5 -- must_fix: correct CBAM complexity claim
- [ ] R6 -- must_fix: soften mechanism claims (or add attribution figure)
- [ ] R7 -- must_fix: positioning vs published few-shot NEU numbers
- [ ] S1 -- should_fix: length control to PRL letter size
- [ ] S2 -- consider: second backbone/dataset
- [ ] S3 -- consider: latency measurement
- [ ] S4 -- consider: figure renumbering + tile labels
- [ ] S5 -- consider: 5 seeds
- [ ] S6 -- should_fix: verified recent literature + qualified gap claim
- [ ] S7 -- consider: title terminology
- [ ] S8 -- consider: per-class results
- [ ] S9 -- should_fix: Table 3 rounding/head note
- [ ] S10 -- should_fix: monotonicity/closing wording

---

## Phase 4 note (full read-through)

All numeric claims in the manuscript were cross-checked against docs/results.md and match (N=20 +1.85 pp and 3/3 seeds; N=50 +0.47 pp; N=100 tie; N=229 saturation; CIFAR 94.55 vs 94.84; params/FLOPs). No fabricated numbers were found. The preprint compiles with 0 errors on Overleaf; length in the 12pt preprint mode is ~10 pages and must be compressed to the journal template before submission (S1).

## Response Letter Instructions

Respond to every Required Revision item by item using the revision-response template; mark changes in the revised manuscript; include a cross-reference table of new sections.
