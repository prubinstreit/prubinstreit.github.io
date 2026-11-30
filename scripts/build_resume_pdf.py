"""Build files/PhilipStrumine.pdf from the content of _pages/resume.md.

The layout reproduces the April 2026 résumé: US Letter, 54pt margins,
13pt bold section headings over a hairline rule, 10.5pt body at 14.7pt
leading. Nimbus Sans in the original is Helvetica-metric, so the base-14
Helvetica faces render near-identically with full Latin-1 coverage.

Usage:
    python scripts/build_resume_pdf.py [output.pdf]
"""

from __future__ import annotations

import sys
from pathlib import Path

import pymupdf

# ── page geometry ────────────────────────────────────────────────────────
PAGE_W, PAGE_H = 612.0, 792.0
LEFT, RIGHT = 54.0, 558.0
TOP, BOTTOM = 54.0, 744.0
WIDTH = RIGHT - LEFT

BULLET_X, BULLET_TEXT_X = 62.4, 69.0
SUB_BULLET_X, SUB_TEXT_X = 76.0, 86.5

# ── type ─────────────────────────────────────────────────────────────────
# MuPDF bundles the URW base-35 faces: Nimbus Sans, the Helvetica-metric
# clone the original résumé embedded. Embedding them keeps the metrics
# identical AND gives full glyph coverage -- the base-14 names alone encode
# through Latin-1, which turns en dashes and bullets into middle dots.
REG, BOLD, ITAL = "NSreg", "NSbold", "NSital"
FACES = {REG: pymupdf.Font("helv"), BOLD: pymupdf.Font("hebo"), ITAL: pymupdf.Font("heit")}
BODY, LEAD = 10.5, 14.7
INK = (0x11 / 255, 0x11 / 255, 0x11 / 255)
TEXT = (0x33 / 255, 0x33 / 255, 0x33 / 255)
MUTED = (0x55 / 255, 0x55 / 255, 0x55 / 255)
LINK = (0x00 / 255, 0x56 / 255, 0xB3 / 255)
RULE = (0.20, 0.20, 0.20)  # measured off the original: #333333

# ── vertical rhythm, measured off the original ───────────────────────────
RULE_BELOW_HEADING = 8.9
RULE_TO_BODY = 17.5
GAP_BEFORE_SECTION = 26.4
GAP_BETWEEN_BULLETS = 3.0
GAP_EMPLOYER_TO_TITLE = 14.6
GAP_TITLE_TO_BULLETS = 19.2
GAP_BETWEEN_JOBS = 26.0

CONTACT = [
    ("Boston area \u00b7 pstrumine@gmail.com \u00b7 ", MUTED, REG, None),
    ("prubinstreit.github.io", LINK, REG, "https://prubinstreit.github.io"),
    (" \u00b7 ", MUTED, REG, None),
    ("LinkedIn", LINK, REG, "https://www.linkedin.com/in/philip-strumine/"),
    (" \u00b7 ", MUTED, REG, None),
    ("GitHub", LINK, REG, "https://github.com/prubinstreit"),
]

SUMMARY = (
    "Data science leader with a PhD and MS in Applied Economics and an MS in "
    "Mathematical Finance, specializing in building and scaling production-ready machine "
    "learning "
    "solutions. Track record in predictive modeling, causal inference and statistical "
    "analysis to drive business strategy and measure ROI. Experienced engineering "
    "scalable cloud pipelines, leading cross-functional technical teams, and translating "
    "analytical results into decisions for executive leadership."
)

SKILLS = [
    ("Data science & analytics:",
     "Machine learning, predictive modeling, causal inference, statistical analysis, "
     "experimentation (A/B testing), econometrics, operations research."),
    ("Programming:",
     "Python (pandas, scikit-learn, TensorFlow, Spark, Selenium), SQL, R (tidyverse, "
     "Shiny), C++, BASH."),
    ("Data engineering & cloud:",
     "Git, Airflow (Python DAGs), GCP, Vertex AI, BigQuery, Jenkins, CI/CD."),
    ("Tools & visualization:", "Tableau, Stata, MATLAB, Excel, Mathematica."),
]

JOBS = [
    ("Aetna, a CVS Health Company \u2014 Boston, MA",
     "Lead Data Scientist (2025 \u2013 Present) \u00b7 Senior Data Scientist (2022 \u2013 2025)",
     [
         "Direct end-to-end development, deployment and performance tracking of advanced "
         "predictive models, producing insights that optimize enterprise decision-making "
         "and risk analysis.",
         "Build maternity-related campaign and risk models on health insurance claims data "
         "linked with demographic and membership records, applying custom risk-adjustment "
         "processes and measuring clinical outcomes such as preeclampsia.",
         "Engineer and maintain scalable data pipelines using Python DAGs (Airflow), SQL "
         "and GCP to productionize machine learning workflows and success measurement.",
         "Developed and deployed a novel analytical model that improved baseline specificity "
         "by 12%, outperforming previous industry-standard research methods.",
         "Led cross-functional efforts to assess the value of previously unmeasurable "
         "initiatives, securing executive buy-in for strategic refreshes that generated a "
         "35% improvement in ROI.",
         "Consolidated complex, large-scale analyses into clear executive summaries, driving "
         "an 8% YoY operational cost reduction.",
         "Build and lead the cross-functional teams that act on these findings, and mentor "
         "data scientists.",
     ]),
    ("Mount Ida College \u2014 Newton, MA",
     "Chair, Senator, and Assistant Professor, Mathematics (2012 \u2013 2018)",
     [
         "Directed a 10-faculty mathematics department, serving as technical leader and "
         "subject matter expert while managing administrative operations and strategic "
         "planning.",
         "Designed and modernized the curriculum to integrate foundational machine learning, "
         "applied statistics and data science principles.",
     ]),
    ("Success Schools \u2014 Philadelphia, PA",
     "Co-Founder and Chief Data Officer (2010 \u2013 2012)",
     [
         "Co-founded a startup contracting with public and private school systems to provide "
         "turnkey operations for challenging student populations; oversaw all finance and "
         "information technology.",
         "Built and managed the IT infrastructure and financial operations, including "
         "accounting and regulatory compliance mechanisms.",
         "Identified and acted on a new market segment, increasing YoY revenue 150%, and "
         "restructured the compensation package to reduce costs 20% without compromising "
         "employee satisfaction or the company's ability to secure talent.",
     ]),
    ("eLayaway \u2014 Tallahassee, FL",
     "Co-Founder and Vice President, Analytics (2006 \u2013 2009)",
     [
         "Established and led the advanced analytics function for an online payments startup, "
         "architecting the core analytical engine to model future revenue and operational "
         "costs.",
         "Engineered custom data pipelines to analyze the customer base and forecast user "
         "behavior, increasing the ROI of annual marketing initiatives by over 27%.",
         "Increased angel investment capital 7% in one year by augmenting investor "
         "presentations with live website analytics.",
     ]),
]

EDUCATION = [
    ("PhD, Applied Economics", "\u2014 Northeastern University, Boston, MA",
     "Dissertation on a health insurance campaign to reduce preeclampsia among pregnant members."),
    ("MS, Applied Economics", "\u2014 Northeastern University, Boston, MA", None),
    ("MS, Mathematical Finance",
     "\u2014 Boston University Graduate School of Management, Boston, MA", None),
    ("BS, Applied Mathematics", "\u2014 University of Florida, Gainesville, FL", None),
]


class Resume:
    def __init__(self) -> None:
        self.doc = pymupdf.open()
        self.page = None
        self.y = 0.0
        self._new_page()

    def _new_page(self) -> None:
        self.page = self.doc.new_page(width=PAGE_W, height=PAGE_H)
        for alias, face in FACES.items():
            self.page.insert_font(fontname=alias, fontbuffer=face.buffer)
        self.y = TOP

    def _room(self, need: float) -> None:
        if self.y + need > BOTTOM:
            self._new_page()

    @staticmethod
    def _measure(text: str, font: str, size: float) -> float:
        return FACES[font].text_length(text, size)

    @classmethod
    def _wrap(cls, text: str, font: str, size: float, width: float) -> list[str]:
        words, lines, cur = text.split(), [], ""
        for w in words:
            trial = f"{cur} {w}".strip()
            if cls._measure(trial, font, size) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines

    def _line(self, x: float, text: str, font: str, size: float, color) -> None:
        self.page.insert_text((x, self.y), text, fontname=font, fontsize=size, color=color)

    def paragraph(self, text: str, x: float, width: float, *, font=REG,
                  size=BODY, color=TEXT, bullet: str | None = None,
                  bullet_x: float = 0.0) -> None:
        lines = self._wrap(text, font, size, width)
        self._room(LEAD * len(lines))
        for i, ln in enumerate(lines):
            if i == 0 and bullet:
                self._line(bullet_x, bullet, REG, size, color)
            self._line(x, ln, font, size, color)
            self.y += LEAD
        self.y -= LEAD

    def rich_paragraph(self, head: str, tail: str, x: float, width: float,
                       *, bullet: str | None = None, bullet_x: float = 0.0) -> None:
        """A bold run followed by a regular run, wrapped as one block."""
        head_w = self._measure(head + " ", BOLD, BODY)
        first = self._wrap(tail, REG, BODY, width - head_w)
        first_line = first[0] if first else ""
        rest = " ".join(first[1:]) if len(first) > 1 else ""
        rest_lines = self._wrap(rest, REG, BODY, width) if rest else []

        self._room(LEAD * (1 + len(rest_lines)))
        if bullet:
            self._line(bullet_x, bullet, REG, BODY, TEXT)
        self._line(x, head, BOLD, BODY, TEXT)
        self._line(x + head_w, first_line, REG, BODY, TEXT)
        self.y += LEAD
        for ln in rest_lines:
            self._line(x, ln, REG, BODY, TEXT)
            self.y += LEAD
        self.y -= LEAD

    def header(self) -> None:
        name = "Philip Strumine"
        w = self._measure(name, BOLD, 24)
        self.y = 58.8
        self._line((PAGE_W - w) / 2, name, BOLD, 24, INK)

        total = sum(self._measure(t, f, 10) for t, _, f, _ in CONTACT)
        x = (PAGE_W - total) / 2
        self.y = 89.9
        for text, color, font, url in CONTACT:
            self._line(x, text, font, 10, color)
            tw = self._measure(text, font, 10)
            if url:
                self.page.insert_link({
                    "kind": pymupdf.LINK_URI, "uri": url,
                    "from": pymupdf.Rect(x, self.y - 10, x + tw, self.y + 3),
                })
            x += tw
        self.y = 119.2

    def _heading(self, title: str) -> None:
        self._line(LEFT, title, BOLD, 13, INK)
        rule_y = self.y + RULE_BELOW_HEADING
        self.page.draw_line((LEFT, rule_y), (RIGHT, rule_y), color=RULE, width=0.8)
        self.y = rule_y + RULE_TO_BODY

    def section(self, title: str) -> None:
        self._room(RULE_BELOW_HEADING + RULE_TO_BODY + LEAD)
        self._heading(title)

    def build(self) -> pymupdf.Document:
        self.header()
        self._heading("LEAD DATA SCIENTIST & APPLIED ECONOMIST")

        self.paragraph(SUMMARY, LEFT, WIDTH)
        self.y += GAP_BEFORE_SECTION

        self.section("TECHNICAL EXPERTISE")
        for i, (head, tail) in enumerate(SKILLS):
            if i:
                self.y += LEAD + GAP_BETWEEN_BULLETS
            self.rich_paragraph(head, tail, BULLET_TEXT_X, RIGHT - BULLET_TEXT_X,
                                bullet="• ", bullet_x=BULLET_X)
        self.y += GAP_BEFORE_SECTION

        self.section("PROFESSIONAL EXPERIENCE")
        for j, (employer, title, bullets) in enumerate(JOBS):
            if j:
                self.y += GAP_BETWEEN_JOBS
            self._room(LEAD * 4)
            self._line(LEFT, employer, BOLD, 11, TEXT)
            self.y += GAP_EMPLOYER_TO_TITLE
            self._line(LEFT, title, ITAL, BODY, TEXT)
            self.y += GAP_TITLE_TO_BULLETS
            for k, b in enumerate(bullets):
                if k:
                    self.y += LEAD + GAP_BETWEEN_BULLETS
                self.paragraph(b, BULLET_TEXT_X, RIGHT - BULLET_TEXT_X,
                               bullet="• ", bullet_x=BULLET_X)
        self.y += GAP_BEFORE_SECTION

        self.section("EDUCATION")
        for i, (head, tail, note) in enumerate(EDUCATION):
            if i:
                self.y += LEAD + GAP_BETWEEN_BULLETS
            self.rich_paragraph(head, tail, BULLET_TEXT_X, RIGHT - BULLET_TEXT_X,
                                bullet="• ", bullet_x=BULLET_X)
            if note:
                self.y += LEAD
                self.paragraph(note, SUB_TEXT_X, RIGHT - SUB_TEXT_X,
                               bullet="– ", bullet_x=SUB_BULLET_X)

        self.doc.set_metadata({
            "title": "Philip Strumine — Résumé",
            "author": "Philip Strumine",
            "subject": "Lead Data Scientist & Applied Economist",
            "creator": "scripts/build_resume_pdf.py",
            "producer": "PyMuPDF",
        })
        return self.doc


def main() -> None:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("files/PhilipStrumine.pdf")
    doc = Resume().build()
    doc.subset_fonts()  # embed only the glyphs actually used
    doc.save(str(out), deflate=True, garbage=4)
    print(f"wrote {out} ({out.stat().st_size:,} bytes, {doc.page_count} pages)")


if __name__ == "__main__":
    main()
