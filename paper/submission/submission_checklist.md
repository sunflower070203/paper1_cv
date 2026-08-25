# PRL Submission Checklist (dca-defect-classification)

Target: Pattern Recognition Letters (Elsevier), regular paper.
Status: Round 2 sent back by technical check (PRLETTERS-D-26-01990) — fixing comments: (1) form must be single-page only; (2) manuscript must use the PRL template (elsarticle + prletters.sty). Template conversion done in Overleaf; final 0-error compile + download pending network restore.

## Manuscript package

- [x] `paper/main.tex` — converted to PRL template: `\documentclass[times,twocolumn,final,authoryear]{elsarticle}` + `\usepackage{prletters}` (5 pages at 210×280 mm, author-year, model2-names refs)
- [x] Figures: `fig1_fewshot_curve.pdf`, `fig2_neu_samples.pdf`
- [x] `paper/references.bib`
- [x] CRediT authorship contribution statement (in manuscript)
- [x] Funding statement (in manuscript)
- [x] Declaration of competing interest (in manuscript)
- [x] Use of AI tools statement (in manuscript)
- [x] Highlights: `paper/submission/Highlights.txt` (5 bullets, each ≤85 chars; filename contains "Highlights" as PRL requires)
- [x] Cover letter PDF: `paper/submission/cover_letter.pdf` (Markdown does NOT render in EM — use PDF)
- [x] Response to Technical Check Results: `paper/submission/Response_to_Technical_Check_Results.pdf`
- [x] Authorship form single-page: `paper/submission/Authorship_Confirmation_only.pdf` (page 1 only, hand-signed via 夸克编辑) — replaces the 6-page form
- [x] PRL official template downloaded: `paper/templates/prletter-28012014/` (elsarticle.cls + prletters.sty + model2-names.bst + sample)
- [x] `elsevier-logo.pdf` (Elsevier header logo required by prletters.sty; from official Elsevier template package) available in the Overleaf project
- [x] Manuscript rebuilt with PRL template compiled 0-error (5 pages, 210×280 mm, logo embedded) and final PDF saved as `paper/manuscript_PRL_v2.pdf`

## Author / institution items

- [x] Author: Hao Sun (Chien-Shiung Wu College, Southeast University)
- [x] Corresponding email: 213254234@seu.edu.cn
- [x] Authorship form downloaded from Guide for Authors (`promis_misc/patrec-authorship-and-formatting.pdf`); pre-filled and hand-signed

## Optional but recommended

- [ ] Graphical abstract — 531 x 1328 px (portrait, ~5 x 13 cm readable); can reuse the DCA module figure
- [ ] Suggested reviewers — only if you have real names (do not fabricate)

## On the submission portal (Editorial Manager)

- [ ] Portal URL: https://www.editorialmanager.com/PRLETTERS/ (do not use /patrec/ — that slug is gone and redirects to the vendor homepage)

- [ ] Choose article type: Research Paper
- [ ] Upload Highlights as a separate file (not in manuscript)
- [ ] Upload Cover Letter as PDF (markdown file will render as raw text)
- [ ] Upload signed Authorship & Formats form under "Cover letter" item type (the type "Confirmation of Authorship" does NOT exist in the Incomplete-Submission flow — verified; the office's email itself instructs "Cover Letter")
- [ ] Upload Response to Technical Check Results as "Supplementary material" with Description: "Response to Technical Check Results (PRLETTERS-D-26-01990)" (its own item type does NOT exist in this flow — verified)
- [ ] Upload manuscript (PDF from Overleaf)
- [ ] Complete metadata: title, abstract, keywords (channel attention / few-shot learning / industrial defect classification / NEU surface defect database / data scarcity)
- [ ] Confirm no funding, no competing interests
- [ ] Tick the AI-disclosure checkbox honestly: AI used for language/formatting assistance only; experiments and analysis are the author's own
- [ ] Complete ALL wizard steps including Build PDF → preview (cover letter renders, manuscript double-column, 7 pages) → Approve
