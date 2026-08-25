"""Regenerate the PRL submission PDFs (cover letter + response to technical check).

Run:  python make_submission_pdfs.py
Outputs (overwritten in place):
  paper/submission/cover_letter.pdf
  paper/submission/Response_to_Technical_Check_Results.pdf
"""

import os

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer


ROOT = os.path.dirname(os.path.abspath(__file__))
LEFT = ParagraphStyle(
    "left", fontName="Helvetica", fontSize=10.5, leading=15,
    spaceAfter=2)
JUST = ParagraphStyle(
    "just", parent=LEFT, alignment=4, spaceAfter=9)


def _paragraph(text):
    return Paragraph(
        text.replace("&", "&amp;"),
        JUST)


def build_cover_letter(path):
    story = [
        Paragraph("Hao Sun", LEFT),
        Paragraph("Chien-Shiung Wu College, Southeast University", LEFT),
        Paragraph("Email: 213254234@seu.edu.cn", LEFT),
        Paragraph("25 August 2026", LEFT),
        Spacer(1, 0.55 * cm),
        Paragraph("Dear Editors,", JUST),
        _paragraph(
            'I am resubmitting the manuscript "Dual-Pooling Channel Attention for '
            "Data-Scarce Industrial Surface Defect Classification\" (Ref. PRLETTERS-D-26-01990) "
            "for consideration as a regular paper in Pattern Recognition Letters. The manuscript "
            "has been revised to address the technical check comments; a point-by-point response "
            "is uploaded separately."),
        _paragraph(
            "The two comments from the technical check have been fully addressed: (i) the "
            "Authorship Confirmation attachment now contains only the signed confirmation page, "
            "and (ii) the manuscript is typeset in the journal's official double-column template "
            "(Elsevier elsarticle with the Pattern Recognition Letters style), five pages "
            "including references."),
        _paragraph(
            "The paper studies a practical question that the attention literature has largely "
            "left unexamined: how do channel attention modules such as SE and CBAM behave when "
            "only tens of labeled images per class are available? I propose a dual-pooling "
            "channel attention module (DCA) that aggregates average- and max-pooled channel "
            "statistics through two independent MLPs, and evaluate it on the NEU surface defect "
            "database under per-class training budgets of 20, 50, 100, and 229 images. The main "
            "finding is that the module outperforms SE by 1.85 percentage points on average at 20 "
            "images per class (winning on all three seeds), remains competitive with CBAM, and "
            "that this advantage narrows monotonically as the data budget grows, disappearing on "
            "fully supervised CIFAR-10. The result is a clear, evidence-driven takeaway: "
            "attention design should be evaluated under data scarcity, not only on data-abundant "
            "benchmarks."),
        _paragraph(
            "I believe the work fits PRL well: it is a focused, self-contained empirical study "
            "with a single transferable conclusion, and it falls squarely within the journal's "
            "pattern-recognition scope. All experiments are reproducible; code, model "
            "definitions, and figure-generation scripts are publicly available, and the NEU data "
            "provenance is documented in the repository. This manuscript has not been published "
            "or submitted elsewhere. The research received no specific funding, and the author "
            "declares no competing interests."),
        Paragraph("Thank you for your consideration.", JUST),
        Spacer(1, 0.2 * cm),
        Paragraph("Sincerely,", JUST),
        Paragraph("Hao Sun", JUST),
    ]
    SimpleDocTemplate(
        path, pagesize=A4, leftMargin=2.4 * cm, rightMargin=2.4 * cm,
        topMargin=2.2 * cm, bottomMargin=2.2 * cm,
        title="Cover Letter", author="Hao Sun").build(story)


def build_response(path):
    head = ParagraphStyle("head", parent=LEFT, fontSize=13, leading=18,
                          spaceAfter=10)
    story = [
        Paragraph("Response to Technical Check Results", head),
        Paragraph("Manuscript: PRLETTERS-D-26-01990", LEFT),
        Paragraph("Title: Dual-Pooling Channel Attention for Data-Scarce Industrial Surface "
                  "Defect Classification", LEFT),
        Paragraph("Journal: Pattern Recognition Letters", LEFT),
        Paragraph("Date: 25 August 2026", LEFT),
        Spacer(1, 0.55 * cm),
        _paragraph(
            "We thank the editorial office for the technical check. The manuscript has been "
            "revised accordingly, and each comment is addressed below."),
        _paragraph(
            "<b>Comment 1 (Confirmation of authorship form).</b> The Authorship Confirmation "
            "attachment now contains only the signed confirmation page; the template pages for "
            "the graphical abstract, highlights and manuscript that previously accompanied the "
            "form have been removed."),
        _paragraph(
            "<b>Comment 2 (Manuscript format).</b> The manuscript is now typeset with the "
            "official Pattern Recognition Letters template (Elsevier elsarticle class with the "
            "prletters style), in double-column format at 210 x 280 mm, five pages including "
            "text, figures, tables and references. The layout was verified in the "
            "system-generated PDF preview."),
        _paragraph(
            "We believe the manuscript now complies with the journal's formatting requirements."),
    ]
    SimpleDocTemplate(
        path, pagesize=A4, leftMargin=2.4 * cm, rightMargin=2.4 * cm,
        topMargin=2.2 * cm, bottomMargin=2.2 * cm,
        title="Response to Technical Check Results",
        author="Hao Sun").build(story)


if __name__ == "__main__":
    build_cover_letter(os.path.join(ROOT, "cover_letter.pdf"))
    build_response(os.path.join(ROOT, "Response_to_Technical_Check_Results.pdf"))
    print("written: cover_letter.pdf, Response_to_Technical_Check_Results.pdf")
