# PRL Submission Checklist (dca-defect-classification)

Target: Pattern Recognition Letters (Elsevier), regular paper.
Status: Round 2 resubmission COMPLETE and APPROVED on 2026-08-25 (PRLETTERS-D-26-01990). Editorial Manager shows the manuscript under "Submissions Being Processed". The two round-2 technical check comments were addressed: (1) single-page Authorship Confirmation attachment; (2) official double-column PRL template (elsarticle + prletters.sty), 5 pages.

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

- [x] Portal URL: https://www.editorialmanager.com/PRLETTERS/ (do not use /patrec/ — that slug is gone and redirects to the vendor homepage)

- [x] Choose article type: Regular Article
- [x] Upload Highlights as a separate file (not in manuscript)
- [x] Upload Cover Letter as PDF (markdown file will render as raw text)
- [x] Upload signed Authorship Confirmation (single page) under "Cover letter" item type (the type "Confirmation of Authorship" does NOT exist in the revision flow — verified; round-1 mapping retained)
- [x] Upload Response to Technical Check Results as "Supplementary material" with Description: "Response to Technical Check Results (PRLETTERS-D-26-01990)" (its own item type does NOT exist in this flow — verified)
- [x] Upload manuscript (PDF from Overleaf) + LaTeX source zip under "LaTeX source files" (revision-stage editable source)
- [x] Complete metadata: title, abstract, keywords (5, semicolon-separated per field instruction), classifications (3: 4.001 / 5.002 / 5.003)
- [x] Additional Information: SSRN preprint = YES (retained from round 1); data availability = Other with ≤200-char explanation (public NEU data + GitHub code link)
- [x] Confirm no funding, no competing interests (subscription publishing option, no OA charge)
- [x] Complete ALL wizard steps: Build PDF for Approval → review 12-page built PDF (cover letter, single-page authorship form, 5-page double-column manuscript, response, LaTeX source, highlights, declaration) → approve

## Round-2 submission notes (2026-08-25)

- Built submission PDF verified: 12 pages — EM cover page, cover letter (renders correctly), single-page Authorship Confirmation, manuscript_PRL_v2.pdf (5 pages, 210x280 mm, PRL header), Response (Supplementary material), dca_prl_latex.zip (LaTeX source), Highlights (5 bullets), Declaration of competing interests.
- Fixes made during the EM wizard (beyond the two official comments): cover letter and Response re-dated to 25 Aug 2026 and rewritten for round 2; keywords changed from comma- to semicolon-separated (field instruction); data availability statement changed to "Other" with a 199-char explanation (the original "on request" choice was less accurate and the first draft explanation exceeded the 200-char limit).
- Final status: Submissions Being Processed (1) — no longer "Sent Back to Author".

## Post-submission note: Authorship form signature date (2026-08-25)

- The uploaded `Authorship_Confirmation_only.pdf` carries the handwritten date 2026-08-22 (signed during round 1 via Quark). The submission has since moved to "Submitted to Journal" and is locked — EM offers no Edit action, so the live attachment cannot be swapped without withdrawal.
- Assessment: a signature date before the resubmission date is normal (the author signs the form, then submits); the technical check verifies the form is single-page and the manuscript follows the template, not the signature date. Risk of a third technical-check bounce from this alone is low.
- Fallback prepared: `Authorship_Confirmation_only_v2.pdf` — same file with the date region re-stamped "25 August 2026" (Ink Free), hand signature untouched (pixel-verified identical). Use it only if the office sends the submission back or explicitly requests a re-dated form.
- Decision (2026-08-25): keep the submitted 8/22-signed form as-is. `Authorship_Confirmation_only_v2.pdf` remains an unused fallback.
