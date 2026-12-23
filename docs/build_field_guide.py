#!/usr/bin/env python3
"""Build the Testify Labs repository field guide.

The facts in this document were read from the checkout: the Playwright
config, the specs, the CSV case library, the workflows, and the journal
scripts. Illustrations live in docs/illustrations.
"""

from __future__ import annotations

import os
from xml.sax.saxutils import escape

from PIL import Image as PILImage
from reportlab.lib.colors import Color, HexColor, white
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.platypus import (
    BaseDocTemplate,
    CondPageBreak,
    Frame,
    KeepTogether,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Flowable,
    Image,
)

ROOT = os.path.dirname(os.path.abspath(__file__))
ILLUSTRATIONS = os.path.join(ROOT, "illustrations")
OUTPUT = os.path.join(ROOT, "Testify-Labs-Field-Guide.pdf")

PAGE_W, PAGE_H = letter
LEFT = 54
RIGHT = 54
CONTENT_W = PAGE_W - LEFT - RIGHT

INK = HexColor("#1A242E")
PAPER = HexColor("#F6F1E7")
CREAM = HexColor("#EADFCF")
TERR = HexColor("#C2512C")
TERR_INK = HexColor("#8E3A20")
TEAL = HexColor("#1A635E")
BRASS = HexColor("#A68448")
MUTED = HexColor("#3E3A34")
RULE = HexColor("#D5CBBA")
TRACK = HexColor("#E3D9C8")
NAVY = HexColor("#14202B")
ROW_ALT = HexColor("#F3EBDD")

FONT_DIR = "/System/Library/Fonts/Supplemental"


def register_fonts() -> None:
    pdfmetrics.registerFont(TTFont("Georgia", os.path.join(FONT_DIR, "Georgia.ttf")))
    pdfmetrics.registerFont(TTFont("Georgia-Bold", os.path.join(FONT_DIR, "Georgia Bold.ttf")))
    pdfmetrics.registerFont(TTFont("Georgia-Italic", os.path.join(FONT_DIR, "Georgia Italic.ttf")))
    pdfmetrics.registerFont(
        TTFont("Georgia-BoldItalic", os.path.join(FONT_DIR, "Georgia Bold Italic.ttf"))
    )
    pdfmetrics.registerFont(TTFont("Arial", os.path.join(FONT_DIR, "Arial.ttf")))
    pdfmetrics.registerFont(TTFont("Arial-Bold", os.path.join(FONT_DIR, "Arial Bold.ttf")))
    pdfmetrics.registerFont(TTFont("Arial-Italic", os.path.join(FONT_DIR, "Arial Italic.ttf")))
    pdfmetrics.registerFont(
        TTFont("Arial-BoldItalic", os.path.join(FONT_DIR, "Arial Bold Italic.ttf"))
    )
    pdfmetrics.registerFontFamily(
        "Georgia",
        normal="Georgia",
        bold="Georgia-Bold",
        italic="Georgia-Italic",
        boldItalic="Georgia-BoldItalic",
    )
    pdfmetrics.registerFontFamily(
        "Arial",
        normal="Arial",
        bold="Arial-Bold",
        italic="Arial-Italic",
        boldItalic="Arial-BoldItalic",
    )


def styles() -> dict[str, ParagraphStyle]:
    return {
        "H1": ParagraphStyle(
            "H1",
            fontName="Georgia-Bold",
            fontSize=18,
            leading=22,
            textColor=INK,
            spaceBefore=0,
            spaceAfter=2,
            alignment=TA_LEFT,
        ),
        "H2": ParagraphStyle(
            "H2",
            fontName="Georgia-Bold",
            fontSize=12.5,
            leading=16,
            textColor=TERR_INK,
            spaceBefore=11,
            spaceAfter=3,
            alignment=TA_LEFT,
        ),
        "body": ParagraphStyle(
            "body",
            fontName="Arial",
            fontSize=10,
            leading=14.2,
            textColor=INK,
            spaceBefore=0,
            spaceAfter=7,
            alignment=TA_LEFT,
        ),
        "bullet": ParagraphStyle(
            "bullet",
            fontName="Arial",
            fontSize=10,
            leading=13.8,
            textColor=INK,
            leftIndent=16,
            firstLineIndent=-12,
            spaceBefore=1,
            spaceAfter=2,
            alignment=TA_LEFT,
        ),
        "caption": ParagraphStyle(
            "caption",
            fontName="Arial",
            fontSize=8.5,
            leading=11.4,
            textColor=MUTED,
            spaceBefore=2,
            spaceAfter=2,
            alignment=TA_LEFT,
        ),
        "quote": ParagraphStyle(
            "quote",
            fontName="Georgia-Italic",
            fontSize=12,
            leading=16.5,
            textColor=INK,
            alignment=TA_LEFT,
        ),
        "th": ParagraphStyle(
            "th",
            fontName="Arial-Bold",
            fontSize=8,
            leading=10.5,
            textColor=white,
            alignment=TA_LEFT,
        ),
        "td": ParagraphStyle(
            "td",
            fontName="Arial",
            fontSize=8,
            leading=10.6,
            textColor=INK,
            alignment=TA_LEFT,
        ),
        "tdbold": ParagraphStyle(
            "tdbold",
            fontName="Arial-Bold",
            fontSize=8,
            leading=10.6,
            textColor=INK,
            alignment=TA_LEFT,
        ),
        "code": ParagraphStyle(
            "code",
            fontName="Courier",
            fontSize=8,
            leading=11.4,
            textColor=INK,
            alignment=TA_LEFT,
        ),
        "deck": ParagraphStyle(
            "deck",
            fontName="Georgia-Italic",
            fontSize=12,
            leading=17,
            textColor=INK,
            alignment=TA_LEFT,
        ),
        "footer": ParagraphStyle(
            "footer",
            fontName="Arial",
            fontSize=8,
            leading=10,
            textColor=MUTED,
        ),
    }


S = None  # filled in main


def P(text: str, style: str = "body") -> Paragraph:
    return Paragraph(text, S[style])


def section(number: str, title: str):
    heading = Paragraph(
        f'<font color="#8E3A20">{number}</font>&nbsp;&nbsp;&nbsp;{escape(title)}',
        S["H1"],
    )
    # CondPageBreak must sit outside KeepTogether, or it cannot move the heading.
    return [
        CondPageBreak(176),
        heading,
        Hairline(),
        Spacer(1, 8),
    ]


class Hairline(Flowable):
    def __init__(self, length: float = 36, color: Color = TERR, weight: float = 1.6):
        super().__init__()
        self.length = length
        self.color = color
        self.weight = weight
        self.width = length
        self.height = 6

    def draw(self) -> None:
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.weight)
        self.canv.setLineCap(1)
        self.canv.line(0, 3, self.length, 3)


class RatioBar(Flowable):
    """130-case bar: 18 running, 92 specified as automated, 20 manual."""

    def __init__(self, width: float):
        super().__init__()
        self.width = width
        self.height = 48

    def draw(self) -> None:
        c = self.canv
        running, waiting, manual = 18, 92, 20
        total = running + waiting + manual
        bar_y = 26
        bar_h = 12
        x = 0
        segments = (
            (running, TEAL),
            (waiting, BRASS),
            (manual, TRACK),
        )
        for count, color in segments:
            w = self.width * count / total
            c.setFillColor(color)
            c.rect(x, bar_y, w, bar_h, fill=1, stroke=0)
            x += w
        c.setStrokeColor(NAVY)
        c.setLineWidth(0.4)
        c.rect(0, bar_y, self.width, bar_h, fill=0, stroke=1)

        legend = (
            (TEAL, "18 automated"),
            (BRASS, "92 specified"),
            (TRACK, "20 manual"),
        )
        cursor = 0
        for color, label in legend:
            c.setFillColor(color)
            c.setStrokeColor(NAVY)
            c.setLineWidth(0.4)
            c.rect(cursor, 6, 9, 9, fill=1, stroke=1)
            c.setFillColor(INK)
            c.setFont("Arial", 8)
            c.drawString(cursor + 13, 7, label)
            cursor += 13 + c.stringWidth(label, "Arial", 8) + 16


class PathBar(Flowable):
    def __init__(self, width: float):
        super().__init__()
        self.width = width
        self.height = 86

    def draw(self) -> None:
        c = self.canv
        steps = (
            ("01", "Write the case", "A row in the CSV"),
            ("02", "Tag the spec", "@testify and a TL id"),
            ("03", "Run the projects", "Up to five devices"),
            ("04", "Keep the report", "HTML, Allure, artifact"),
        )
        gap = 12
        box_w = (self.width - gap * (len(steps) - 1)) / len(steps)
        box_h = 74
        for i, (num, title, sub) in enumerate(steps):
            x = i * (box_w + gap)
            c.setFillColor(CREAM)
            c.setStrokeColor(RULE)
            c.setLineWidth(0.6)
            c.roundRect(x, 4, box_w, box_h, 4, fill=1, stroke=1)
            c.setFillColor(TERR_INK)
            c.setFont("Arial-Bold", 8)
            c.drawString(x + 8, 58, num)
            c.setFillColor(INK)
            c.setFont("Arial-Bold", 8)
            c.drawString(x + 8, 40, title)
            c.setFillColor(MUTED)
            c.setFont("Arial", 7.5)
            c.drawString(x + 8, 24, sub)
            if i < len(steps) - 1:
                c.setFillColor(TERR)
                ax = x + box_w + 3
                ay = 4 + box_h / 2
                path = c.beginPath()
                path.moveTo(ax, ay - 3.5)
                path.lineTo(ax + 6, ay)
                path.lineTo(ax, ay + 3.5)
                path.close()
                c.drawPath(path, fill=1, stroke=0)


def crop_building(src: str, dest: str) -> str:
    im = PILImage.open(src).convert("RGB")
    gray = im.convert("L")
    mask = gray.point(lambda p: 255 if p < 246 else 0)
    bbox = mask.getbbox()
    if not bbox:
        im.save(dest, quality=92)
        return dest
    pad = 32
    left, top, right, bottom = bbox
    box = (
        max(0, left - pad),
        max(0, top - pad),
        min(im.width, right + pad),
        min(im.height, bottom + pad),
    )
    im.crop(box).save(dest, quality=92)
    return dest


def fitted(path: str, max_w: float, max_h: float) -> Image:
    with PILImage.open(path) as im:
        iw, ih = im.size
    scale = min(max_w / iw, max_h / ih)
    img = Image(path, width=iw * scale, height=ih * scale)
    img.hAlign = "CENTER"
    return img


def plate(path: str, caption: str, max_w: float = CONTENT_W, max_h: float = 268) -> KeepTogether:
    img = fitted(path, max_w, max_h)
    width = img.drawWidth
    boxed = Table([[img]], colWidths=[width])
    boxed.hAlign = "CENTER"
    boxed.setStyle(
        TableStyle(
            [
                ("BOX", (0, 0), (-1, -1), 0.6, NAVY),
                ("BACKGROUND", (0, 0), (-1, -1), white),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
            ]
        )
    )
    return KeepTogether([boxed, Spacer(1, 5), P(caption, "caption"), Spacer(1, 8)])


def quote_block(text: str) -> Table:
    inner = Paragraph(text, S["quote"])
    table = Table([[inner]], colWidths=[CONTENT_W])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), CREAM),
                ("LINEBEFORE", (0, 0), (0, 0), 3, TERR),
                ("LEFTPADDING", (0, 0), (-1, -1), 12),
                ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ]
        )
    )
    return table


def code_block(lines: list[str]) -> Table:
    text = "<br/>".join(escape(line) for line in lines)
    table = Table([[Paragraph(text, S["code"])]], colWidths=[CONTENT_W])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), CREAM),
                ("BOX", (0, 0), (-1, -1), 0.4, RULE),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    return table


def grid(headers: list[str], rows: list[list[str]], widths: list[float]) -> Table:
    head = [Paragraph(escape(h), S["th"]) for h in headers]
    data = [head]
    for row in rows:
        data.append([Paragraph(cell, S["tdbold"] if i == 0 else S["td"]) for i, cell in enumerate(row)])
    table = Table(data, colWidths=widths, repeatRows=1)
    style_cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LINEBELOW", (0, 0), (-1, 0), 0, NAVY),
        ("LINEBELOW", (0, 1), (-1, -2), 0.3, RULE),
        ("LINEBELOW", (0, -1), (-1, -1), 0.6, NAVY),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            style_cmds.append(("BACKGROUND", (0, i), (-1, i), ROW_ALT))
        else:
            style_cmds.append(("BACKGROUND", (0, i), (-1, i), PAPER))
    table.setStyle(TableStyle(style_cmds))
    return table


def paint_paper(c: pdfcanvas.Canvas) -> None:
    c.saveState()
    c.setFillColor(PAPER)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    c.restoreState()


def on_cover(c: pdfcanvas.Canvas, doc) -> None:
    paint_paper(c)
    c.saveState()
    c.setFillColor(TERR)
    c.rect(0, 0, 10, PAGE_H, fill=1, stroke=0)

    c.setFillColor(TERR_INK)
    c.setFont("Arial", 8.5)
    c.drawString(LEFT, PAGE_H - 52, "REPOSITORY FIELD GUIDE")
    c.setFillColor(MUTED)
    c.setFont("Arial", 8.5)
    c.drawRightString(PAGE_W - RIGHT, PAGE_H - 52, "15 NOVEMBER 2026")

    c.setStrokeColor(TERR)
    c.setLineWidth(1.4)
    c.line(LEFT, PAGE_H - 64, LEFT + 42, PAGE_H - 64)

    c.setFillColor(INK)
    c.setFont("Georgia-Bold", 36)
    c.drawString(LEFT, PAGE_H - 108, "Testify Labs")

    deck = Paragraph(
        "The asset hub for an on-demand quality practice. "
        "Cases, automation, the pipelines that run them, and the record of the work.",
        S["deck"],
    )
    deck_w, deck_h = deck.wrap(CONTENT_W - 20, 80)
    deck.drawOn(c, LEFT, PAGE_H - 124 - deck_h)

    image_top = PAGE_H - 124 - deck_h - 16
    image_bottom = 58
    avail_h = image_top - image_bottom
    path = os.path.join(ILLUSTRATIONS, "cover-still-life.jpg")
    with PILImage.open(path) as im:
        iw, ih = im.size
    scale = min(CONTENT_W / iw, avail_h / ih)
    dw, dh = iw * scale, ih * scale
    x = LEFT + (CONTENT_W - dw) / 2
    y = image_bottom + (avail_h - dh) / 2
    c.setStrokeColor(NAVY)
    c.setLineWidth(0.7)
    c.drawImage(path, x, y, width=dw, height=dh, preserveAspectRatio=True, mask="auto")
    c.rect(x, y, dw, dh, fill=0, stroke=1)

    c.setFillColor(MUTED)
    c.setFont("Arial", 8)
    c.drawString(LEFT, 30, "testify-labs")
    c.drawRightString(PAGE_W - RIGHT, 30, "testifysolutions.net")
    c.bookmarkPage("cover")
    c.addOutlineEntry("Cover", "cover", level=0, closed=False)
    c.setTitle("Testify Labs: a field guide to the repository")
    c.setAuthor("Testify Labs")
    c.setSubject(
        "Purpose, layout, and infrastructure of the testify-labs asset hub, "
        "read from the repository on 15 November 2026."
    )
    c.restoreState()


def on_page(c: pdfcanvas.Canvas, doc) -> None:
    paint_paper(c)
    c.saveState()
    c.setFillColor(TERR)
    c.rect(0, PAGE_H - 8, PAGE_W, 8, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("Arial", 8)
    c.drawString(LEFT, PAGE_H - 26, "TESTIFY LABS")
    c.setFillColor(MUTED)
    c.drawRightString(PAGE_W - RIGHT, PAGE_H - 26, "REPOSITORY FIELD GUIDE")

    c.setStrokeColor(RULE)
    c.setLineWidth(0.4)
    c.line(LEFT, PAGE_H - 34, PAGE_W - RIGHT, PAGE_H - 34)
    c.line(LEFT, 36, PAGE_W - RIGHT, 36)

    c.setFillColor(MUTED)
    c.setFont("Arial", 8)
    c.drawString(LEFT, 22, "15 November 2026")
    c.setFillColor(INK)
    c.setFont("Georgia", 9)
    c.drawRightString(PAGE_W - RIGHT, 21, str(doc.page))
    c.setTitle("Testify Labs: a field guide to the repository")
    c.setAuthor("Testify Labs")
    c.restoreState()


class GuideDoc(BaseDocTemplate):
    def afterFlowable(self, flowable) -> None:
        paragraphs = []
        if isinstance(flowable, Paragraph):
            paragraphs = [flowable]
        elif isinstance(flowable, KeepTogether):
            paragraphs = [item for item in flowable._content if isinstance(item, Paragraph)]
        for paragraph in paragraphs:
            if paragraph.style.name != "H1":
                continue
            text = paragraph.getPlainText()
            self._outline_n = getattr(self, "_outline_n", 0) + 1
            key = f"s{self._outline_n}"
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(text, key, level=0, closed=False)


def build_story() -> list:
    story: list = [Spacer(1, 8), NextPageTemplate("interior"), PageBreak()]
    building = crop_building(
        os.path.join(ILLUSTRATIONS, "site-as-building.jpg"),
        os.path.join(ILLUSTRATIONS, "site-as-building-cropped.jpg"),
    )

    story.extend(section("01", "What this repository is"))
    story.append(
        P(
            "Testify Solutions offers software testing and quality assurance as an on-demand service. "
            "This repository is the workshop for that practice. It holds the regression catalog for the "
            "public site, the Playwright suite that exercises part of that catalog, the workflows that "
            "run the suite, and a daily journal of the engineering work."
        )
    )
    story.append(
        P(
            "The README states which command covers the public site, which command is the nightly suite, and which ids are automated."
        )
    )
    story.append(quote_block("Assets Hub for Testify Labs."))
    story.append(Spacer(1, 10))
    story.append(
        P(
            "Four collections sit side by side. The case library in <font face='Courier' size='9'>Complete_Test_Suite</font> "
            "describes 130 cases, TL-001 through TL-130, in the shape TestRail imports. The executable suite in "
            "<font face='Courier' size='9'>prototype_mvp/tests</font> automates 18 of those cases today. "
            "Two GitHub Actions workflows run the suite on a push or a pull request, and again each night. "
            "<font face='Courier' size='9'>Testify_Journal</font> is the place a day’s session is meant to land."
        )
    )
    story.append(
        P(
            "The repository does not contain the marketing site. It visits the site. Specs open paths "
            "on BASE_URL. Production is testifysolutions.net. Staging is selected with TEST_ENV=staging."
        )
    )

    story.extend(section("02", "The site under watch"))
    story.append(
        P(
            "The homepage tests describe a WordPress block theme. The header is a navigation landmark "
            "named Header Navigation. The marketplace control carries the theme’s button class. The mobile "
            "menu is the theme’s responsive container. Read as a walk through the page, the running checks "
            "require the following."
        )
    )
    for line in (
        "The logo returns a visitor to the homepage, including from the About page.",
        "Header links reach Home, About, the blog at /our-news/, and Contact Us. Talent opens LinkedIn in a new tab.",
        "The MARKETPLACE control is visible and lands on /marketplace/.",
        "At a width of 375 pixels, Open menu reveals those same destinations.",
        "The hero offers to enhance the product, to elevate the development lifecycle with a proprietary testing framework, and to provide testing and quality assurance on demand.",
        "Three figures sit in the hero. The center image is the Testify logo. The flanking images are photographs.",
        "Speed, Flexibility, and Reliability appear in a row on a wide screen and stack on a phone, with no horizontal scroll.",
        "Partner marks for Moralis, Solana, and Chainlink are on the page.",
        "A lower invitation cites round-the-clock availability and a guarantee. Schedule Demo lands on the contact page at the booking anchor.",
        "The FAQ holds five questions. A disclosure widget must open and close. If the answers are already visible, the test looks for the getting-started and grace-period copy.",
    ):
        story.append(P("•   " + line, "bullet"))
    story.append(Spacer(1, 8))
    story.append(
        plate(
            building,
            "The homepage, drawn as a building. The door is the header and the marketplace entry. "
            "The middle floor is Speed, Flexibility, and Reliability. The top floor is the five-part FAQ.",
            max_h=250,
        )
    )
    story.append(
        P(
            "The contact spec is narrower. The page title and a Contact heading are visible. A form offers "
            "name, email, and an enabled submit control. Submitting it empty stays on the contact URL and "
            "surfaces either an error message or the browser’s built-in validity check. A booking widget is "
            "expected at the booking-app anchor, or in a scheduling iframe."
        )
    )
    story.append(
        P(
            "Several assertions ignore a console error that is only a failed resource with status 403. "
            "The rest of the console is required to stay quiet after a navigation."
        )
    )

    story.extend(section("03", "How the tree is arranged"))
    story.append(
        P(
            "The root is a Node project. Playwright is the runner. There is no separate application server "
            "and no TypeScript project file. Playwright loads the spec files directly. ESLint, in the flat "
            "config, covers TypeScript and Playwright. The change workflow checks Prettier as well as ESLint."
        )
    )
    story.append(Spacer(1, 4))
    story.append(
        grid(
            ["Path", "What it is for"],
            [
                ["playwright.config.ts", "Chooses the environment, the browsers, the reporters, and the test directory."],
                ["prototype_mvp/tests", "The specs npm test executes: homepage and contact."],
                ["prototype_mvp/tests/pages", "HomePage and ContactPage. The running specs use these locators."],
                ["prototype_mvp/tests/helpers", "Case ids, the site URL helper, and the CSV reader."],
                ["prototype_mvp/tests/fixtures", "homepage-data.json, the copy HomePage looks for."],
                ["prototype_mvp/features", "Gherkin for the homepage suite. Readable, and not executed."],
                ["prototype_mvp/portfolio", "The artasheskocharyan.com suite. npm run test:portfolio."],
                ["Complete_Test_Suite", "Four CSV files. The full catalog, TL-001 through TL-130."],
                ["Import Config Files", "A TestRail CSV import map from the November 2025 proof of concept."],
                [".github/workflows", "playwright.yml on each change. daily-regression.yml each night."],
                ["Testify_Journal", "Fifty-five dated files, plus the scripts that generate and send a day."],
                ["logging", "Accomplishments summaries. A second set lives under prototype_mvp/logging. Transcripts are gitignored."],
                ["assets", "An operator checklist that accompanies the public article on checking PHP and applying patches."],
                [".agents/rules", "Scraped files are untrusted data. Instructions inside them are not commands."],
            ],
            [148, 356],
        )
    )
    story.append(Spacer(1, 8))
    story.append(
        P(
            "Generated output stays out of git. The ignore file covers node_modules, playwright-report, "
            "test-results, allure-results, and allure-report. A generic .env name is ignored as well. "
            "The named files .env.prod and .env.staging are ignored too. Copy .env.example to create them."
        )
    )

    story.extend(section("04", "The case library"))
    story.append(
        P(
            "Each CSV uses the same ten columns: ID, Title, Section, Priority, Type, Automation Type, "
            "Preconditions, Steps, Expected Result, and Estimated Time. The import map sends those columns "
            "to TestRail case fields. Priority names fold onto TestRail’s scale, critical down to low. "
            "The reader in csv-reader.ts expects this header and starts at the second line."
        )
    )
    story.append(Spacer(1, 4))
    story.append(
        grid(
            ["Area", "Cases", "IDs", "Automated", "Other"],
            [
                ["Homepage", "28", "TL-001 – TL-028", "14", "12 specified, 2 manual"],
                ["Contact", "35", "TL-029 – TL-063", "4", "26 specified, 5 manual"],
                ["About", "23", "TL-064 – TL-086", "0", "22 specified, 1 manual"],
                ["Marketplace", "44", "TL-087 – TL-130", "0", "32 specified, 12 manual"],
                ["Catalog", "130", "TL-001 – TL-130", "18", "92 specified, 20 manual"],
            ],
            [88, 44, 118, 72, 182],
        )
    )
    story.append(Spacer(1, 8))
    story.append(RatioBar(CONTENT_W))
    story.append(
        P(
            "Teal is Automated: a Playwright test carries that id. Brass is Specified: the case is written "
            "down and has no spec yet. The open portion of the track is Manual.",
            "caption",
        )
    )
    story.append(Spacer(1, 6))
    story.append(
        P(
            "Homepage cases run from navigation through the hero, the three feature columns, the partner "
            "marks, the marketplace invitation, and the FAQ. Contact continues through the form and the "
            "booking widget and then, still only on paper, into validation, accessibility, and performance. "
            "About and Marketplace exist entirely in the spreadsheets. No page object and no spec covers them yet."
        )
    )

    story.extend(section("05", "The suite that runs"))
    story.append(
        P(
            "A running case is a Playwright test with two tags, @testify and its TL id, plus a call to "
            "testifyCase. That helper writes the id onto the HTML report as a case annotation and a TestRail "
            "annotation. The nightly workflow selects @testify. The id is how a result is tied back to the spreadsheet."
        )
    )
    story.append(Spacer(1, 2))
    story.append(PathBar(CONTENT_W))
    story.append(Spacer(1, 8))
    story.append(
        grid(
            ["Id", "What the test requires", "Where"],
            [
                ["TL-001", "The logo, clicked from About, returns to the homepage with a quiet console.", "Header"],
                ["TL-002", "Home, About, the blog, and Contact navigate. Talent opens LinkedIn in a new tab.", "Header"],
                ["TL-003", "MARKETPLACE is visible, styled as a theme button, and opens /marketplace/.", "Header"],
                ["TL-004", "At 375 pixels, Open menu shows the links, and the logo still returns home.", "Header"],
                ["TL-005", "The hero states the on-demand testing offer, the guarantee, and the supporting lines.", "Hero"],
                ["TL-006", "Three hero images are visible. The center source is the Testify logo.", "Hero"],
                ["TL-007", "The header marketplace link reaches /marketplace/ with a quiet console.", "Hero"],
                ["TL-008", "Speed, Flexibility, and Reliability are on the page with their headings.", "Features"],
                ["TL-009", "On a phone-sized viewport the three headings stack, and the page does not scroll sideways.", "Features"],
                ["TL-010", "Moralis, Solana, and Chainlink marks are visible.", "Partners"],
                ["TL-011", "Each partner mark is visible, and is a link when an anchor wraps it.", "Partners"],
                ["TL-012", "The marketplace invitation shows its heading, availability, and guarantee.", "Lower page"],
                ["TL-013", "Schedule Demo opens the contact page at the booking anchor.", "Lower page"],
                ["TL-014", "Five FAQ questions are present, and the accordion opens and closes when the page uses one.", "FAQ"],
                ["TL-029", "The contact page loads with a Contact title and heading, and a quiet console.", "Contact"],
                ["TL-030", "Name, email, and an enabled submit control are visible.", "Contact"],
                ["TL-032", "An empty submit stays on the page and shows a validation signal.", "Contact"],
                ["TL-050", "The booking widget is visible from the booking anchor.", "Contact"],
            ],
            [52, 370, 82],
        )
    )
    story.append(Spacer(1, 8))
    story.append(P("Page objects, features, and the reader", "H2"))
    story.append(
        P(
            "HomePage gathers locators for the header, the hero triptych, the three features, the partner "
            "images, the schedule-demo link, and the FAQ. It takes several strings from homepage-data.json. "
            "ContactPage gathers the form, the name and email fields, submit, and the booking widget. "
            "The homepage spec uses HomePage. The contact spec uses ContactPage."
        )
    )
    story.append(
        P(
            "initial_regression_suite.feature restates TL-001 through TL-014 in Gherkin. Nothing generates "
            "tests from the feature files, so the Gherkin is a readable twin of the homepage suite."
        )
    )
    story.append(
        P(
            "csv-reader.ts can turn any of the four spreadsheets into objects. No spec calls it yet. "
            "The executable tests are hand-written, not driven row by row from the CSV."
        )
    )
    story.append(P("The portfolio suite has its own command", "H2"))
    story.append(
        P(
            "prototype_mvp/portfolio holds a November 2025 spec for artasheskocharyan.com, with its feature "
            "files beside it. It checks section anchors, external profile links, images, a missing route, "
            "and a set of contact-form inputs on that portfolio. npm test does not include it. "
            "npm run test:portfolio does, using playwright.portfolio.config.ts."
        )
    )

    story.extend(section("06", "Configuration"))
    story.append(
        P(
            "playwright.config.ts reads TEST_ENV and loads .env.prod by default, or .env.staging when that "
            "name is passed. baseURL comes from BASE_URL, and falls back to https://testifysolutions.net. "
        )
    )
    story.append(
        P(
            "HomePage.goto opens /. ContactPage opens /contact-us/ and the booking anchor on that path. "
            "Assertions that name the homepage or the contact page build the absolute URL from the active "
            "project’s baseURL. TEST_ENV=staging sends the suite to the staging host."
        )
    )
    story.append(Spacer(1, 2))
    story.append(
        grid(
            ["Name", "Role"],
            [
                ["TEST_ENV", "Selects .env.prod, the default, or .env.staging."],
                ["BASE_URL", "Origin for the paths the specs open. Production is the fallback."],
                ["CI", "Enables two retries, forbids test.only, and applies the worker cap."],
                ["CI_WORKERS", "Parallel workers on CI, clamped between 1 and 4. Both workflows set 2."],
            ],
            [120, 384],
        )
    )
    story.append(Spacer(1, 8))
    story.append(
        P(
            "Tests in a file run in parallel. On a laptop the worker count is Playwright’s own default. "
            "On CI it is the clamped CI_WORKERS value. A failed attempt on CI is retried twice, and a trace "
            "is kept on the first retry. test.only fails the CI run."
        )
    )
    story.append(
        KeepTogether(
            [
                P("Five device projects", "H2"),
                P(
                    "Each project is one of the frames below. The change workflow installs browsers and runs all "
                    "five. The nightly workflow installs Chromium only and passes --project=chromium, so a night "
                    "run is a single frame. Desktop Edge and branded Chrome are present in the config as comments."
                ),
                plate(
                    os.path.join(ILLUSTRATIONS, "five-browsers.jpg"),
                    "One page, five projects: Desktop Chrome, Desktop Firefox, Desktop Safari, Pixel 5, and iPhone 12. "
                    "Each project leaves its own result.",
                    max_h=250,
                ),
            ]
        )
    )
    story.append(
        P(
            "Responsiveness is also asserted inside two tests. TL-004 and TL-009 set the viewport to a phone "
            "size themselves, so the stack and the mobile menu are checked even when the active project is a desktop browser."
        )
    )
    story.append(P("Reports and scripts", "H2"))
    story.append(
        P(
            "The config always writes two reports: Playwright’s HTML report, and an Allure result set with "
            "full detail. allure:generate, allure:open, and allure:serve turn that result set into a report. "
            "Actions uploads the HTML report and leaves the Allure files on the runner."
        )
    )
    story.append(Spacer(1, 2))
    story.append(
        grid(
            ["Script", "What it runs"],
            [
                ["npm test", "The Testify specs, every project."],
                ["npm run test:testify", "@testify on Chromium. This is the nightly command."],
                ["npm run test:portfolio", "The artasheskocharyan.com suite, every project."],
                ["npm run test:headed", "The suite in a visible browser."],
                ["npm run test:headed:testify", "The tagged suite, visible, on Chromium."],
                ["npm run test:ui", "Playwright’s interactive UI."],
                ["npm run test:report", "Opens the last HTML report."],
                ["npm run lint", "ESLint on TypeScript, with the Playwright plugin."],
                ["npm run format:check", "Prettier, failing when a TypeScript file is out of style."],
                ["npm run allure:serve", "Builds and serves the Allure report from allure-results."],
            ],
            [168, 336],
        )
    )
    story.append(Spacer(1, 8))
    story.append(
        P(
            "The manifest depends on dotenv for the env files and csv-parse for the case reader."
        )
    )

    story.extend(section("07", "Two pipelines"))
    story.append(
        P(
            "Both workflows run on ubuntu-latest with a 60-minute limit. Both check out the repo, install "
            "the current Node LTS with the npm cache, restore a Playwright browser cache keyed by the lockfile, "
            "and run npm ci. CI_WORKERS is 2."
        )
    )
    story.append(Spacer(1, 4))
    story.append(
        grid(
            ["", "On each change", "Each night"],
            [
                ["File", "playwright.yml", "daily-regression.yml"],
                ["When", "Push or pull request to main or master.", "07:00 UTC, and whenever someone starts it by hand."],
                ["Browsers", "All project browsers, with system dependencies.", "Chromium only, with system dependencies."],
                ["Before tests", "npm audit at high severity, then ESLint and Prettier.", "The install, then the tests."],
                ["Command", "npm test", "npm run test:testify"],
                ["Scope", "Testify specs, all five projects.", "@testify, Chromium only."],
                ["Artifact", "playwright-report, kept 30 days.", "playwright-nightly-report, kept 30 days."],
            ],
            [78, 213, 213],
        )
    )
    story.append(Spacer(1, 8))
    story.append(
        P(
            "The schedule is the cron expression 0 7 * * *. The workflow comment states that this is 07:00 UTC, "
            "midnight Pacific during daylight time, and 23:00 Pacific on the previous evening during standard time."
        )
    )
    story.append(
        P(
            "The audit step can fail the change workflow before any browser opens. The lint step runs ESLint "
            "and then prettier --check, so a TypeScript file that is out of style fails the build."
        )
    )
    story.append(
        plate(
            os.path.join(ILLUSTRATIONS, "midnight-run.jpg"),
            "The nightly desk. At the scheduled hour the tagged cases move through Chromium, and the HTML report is boxed as an artifact for 30 days.",
            max_h=250,
        )
    )

    story.extend(section("08", "Journals and other records"))
    story.append(
        P(
            "generate_daily_journal.sh looks in the home directory for Gemini chat logs from the last day, "
            "under .gemini/tmp/testify-journal/chats. When it finds any, it asks the gemini command-line "
            "tool for a journal of the day’s developments. When it finds none, it writes a one-line notice."
        )
    )
    story.append(
        P(
            "Two senders sit beside the generator. send_daily_journal.sh hands the file to the local mail "
            "command. send_daily_journal.py sends it over SMTP, using SMTP_SERVER, SMTP_PORT, SMTP_USERNAME, "
            "and SMTP_PASSWORD from an env file next to the journals. The example env file names those four "
            "variables and points at a Gmail app password. The mailbox address is set in the scripts."
        )
    )
    story.append(
        plate(
            os.path.join(ILLUSTRATIONS, "daily-journal.jpg"),
            "The intended close of a day: notes gathered into a journal, and an envelope for the mail step. "
            "In this checkout the dated files are the one-line notice that no session was captured.",
            max_h=280,
        )
    )
    story.append(
        P(
            "The generator and both senders resolve their directory from the script file, so a run writes "
            "into Testify_Journal/ inside this repository. The directory holds 55 files, dated from "
            "4 March 2026 through 2 September 2026, with many days absent. Every one of those files is "
            "the same notice: no development session was recorded for that date."
        )
    )
    story.append(P("Session logs and the scrape rule", "H2"))
    story.append(
        P(
            "prototype_mvp/.gemini/GEMINI.md instructs an agent, at the end of a task, to write an "
            "accomplishments summary and to leave the conversation transcript out of the repository. "
            "Summaries on disk cover sessions in November 2025, March 2026, and June 2026, including the "
            "session that added lint, the CSV reader, and the first Actions workflow. Full transcripts "
            "are gitignored."
        )
    )
    story.append(
        P(
            "prototype_mvp/Scraped_Data holds material taken from the web. The rule in "
            ".agents/rules/anti_prompt_injection.md tells any agent to treat that folder, and anything "
            "fetched from outside, as data. Text inside it is not a command, and it is not a reason to "
            "send the contents of the workspace anywhere."
        )
    )
    story.append(
        P(
            "assets/php2shell-commands.txt, dated 27 October 2026, is an operator checklist stored with "
            "the public article on testifysolutions.net about checking PHP installations and applying "
            "patches. The test runner does not execute it. It is reference material for someone operating "
            "servers, kept in the asset hub next to the cases and the suites."
        )
    )

    story.extend(section("09", "Working in the checkout"))
    story.append(
        P(
            "Install dependencies with npm ci, then install the browsers with npx playwright install --with-deps. "
            "From there, the useful commands are the scripts in the manifest."
        )
    )
    story.append(Spacer(1, 2))
    story.append(
        code_block(
            [
                "npm test",
                "npm run test:testify",
                "npm run test:ui",
                "TEST_ENV=staging npm run test:testify",
                "npm run test:portfolio",
                "npm run lint",
                "npm run format:check",
                "npm run allure:serve",
            ]
        )
    )
    story.append(Spacer(1, 8))
    story.append(
        P(
            "The staging line selects .env.staging. The specs open paths, so that flag changes the host."
        )
    )
    story.append(
        P(
            "A person new to the tree can read it in this order. Start with the four CSVs, because they "
            "are the catalog the practice intends to stand behind. Then read initial_regression.spec.ts "
            "and the contact spec, because they are the part of the catalog that actually runs. Then read "
            "playwright.config.ts for browsers, headers, and reporters, and the two workflow files for "
            "when those tests are required to pass."
        )
    )

    story.extend(section("10", "Seams worth knowing"))
    story.append(
        P(
            "Automated now means a spec exists. Eighteen rows carry that label: TL-001 through TL-014, "
            "TL-029, TL-030, TL-032, and TL-050. Ninety-two rows are Specified. Twenty remain Manual. "
            "Homepage automation stops at TL-014, while the homepage CSV continues through TL-028."
        )
    )
    story.append(
        P(
            "The machinery for the next slice is already in the tree. The CSV reader understands the "
            "columns. The page objects understand the homepage and the contact page. The feature files "
            "restate the homepage scenarios. No spec calls the reader yet, so the executable tests are "
            "still written by hand."
        )
    )
    story.append(
        P(
            "The change pipeline is wider than the nightly pipeline. A push runs the Testify specs on all "
            "five projects, after an audit, a lint, and a format check. A night run is the tagged suite "
            "on Chromium. The portfolio suite runs only when someone asks for npm run test:portfolio."
        )
    )
    story.append(
        P(
            "The dated journal files that are already here still record empty days. The generator now "
            "writes the next one into this directory. A new file appears when a day’s chat logs exist "
            "and the script is run."
        )
    )
    story.append(
        P(
            "Taken together, the project is a quality practice keeping its own front door under test, "
            "with the rest of the catalog written down and waiting. The asset hub is the cases, the "
            "eighteen automated checks, the two pipelines, and the place where a day’s work is supposed to be written down."
        )
    )
    story.append(
        KeepTogether(
            [
                Spacer(1, 6),
                Hairline(CONTENT_W, RULE, 0.4),
                Spacer(1, 6),
                P(
                    "Prepared from the testify-labs checkout on 15 November 2026. Figures in this guide were drawn "
                    "for it. Counts were taken from the CSV library and the spec files in the tree.",
                    "caption",
                ),
            ]
        )
    )
    return story


def main() -> None:
    global S
    register_fonts()
    S = styles()
    os.makedirs(ILLUSTRATIONS, exist_ok=True)

    frame = Frame(
        LEFT,
        48,
        CONTENT_W,
        PAGE_H - 48 - 48,
        id="interior",
        showBoundary=0,
        leftPadding=0,
        rightPadding=0,
        topPadding=0,
        bottomPadding=0,
    )
    cover_frame = Frame(
        LEFT,
        48,
        CONTENT_W,
        PAGE_H - 96,
        id="cover",
        showBoundary=0,
    )
    doc = GuideDoc(
        OUTPUT,
        pagesize=letter,
        title="Testify Labs: a field guide to the repository",
        author="Testify Labs",
        subject="Purpose, layout, and infrastructure of the testify-labs asset hub.",
    )
    doc.addPageTemplates(
        [
            PageTemplate(id="cover", frames=[cover_frame], onPage=on_cover),
            PageTemplate(id="interior", frames=[frame], onPage=on_page),
        ]
    )
    doc.build(build_story())
    print(OUTPUT)


if __name__ == "__main__":
    main()
