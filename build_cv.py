# /// script
# requires-python = ">=3.10"
# dependencies = ["markdown-it-py==4.0.0", "reportlab==4.4.10"]
# ///

"""Render the CV Markdown in the reference PDF's A4 layout."""

import os
from html import escape
from pathlib import Path

from markdown_it import MarkdownIt
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Frame, PageTemplate, BaseDocTemplate, Paragraph


ROOT = Path(__file__).resolve().parent
MARGIN = 46
TOP_MARGIN = 41


def register_fonts():
    fonts = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
    for name, filename in (
        ("Arial", "arial.ttf"),
        ("Arial-Bold", "arialbd.ttf"),
        ("Arial-Italic", "ariali.ttf"),
        ("Arial-BoldItalic", "arialbi.ttf"),
    ):
        pdfmetrics.registerFont(TTFont(name, str(fonts / filename)))
    pdfmetrics.registerFontFamily(
        "Arial", normal="Arial", bold="Arial-Bold",
        italic="Arial-Italic", boldItalic="Arial-BoldItalic",
    )


def inline_markup(tokens):
    tags = {
        "strong_open": "<b>", "strong_close": "</b>",
        "em_open": "<i>", "em_close": "</i>",
        "link_close": "</u></a>", "softbreak": " ", "hardbreak": "<br/>",
    }
    for token in tokens:
        if token.type == "text":
            yield escape(token.content)
        elif token.type == "code_inline":
            yield f'<font name="Courier">{escape(token.content)}</font>'
        elif token.type == "link_open":
            url = escape(token.attrGet("href"), quote=True)
            yield f'<a href="{url}" color="#1155cc"><u>'
        else:
            yield tags[token.type]


def cv_story(markdown):
    body = ParagraphStyle(
        "Body", fontName="Arial", fontSize=10.5, leading=12.65, spaceAfter=4,
    )
    title = ParagraphStyle(
        "Name", parent=body, fontSize=20, leading=23.5, spaceAfter=5,
        keepWithNext=True,
    )
    subtitle = ParagraphStyle(
        "Subtitle", parent=body, fontSize=11, leading=13.25,
        textColor=HexColor("#666666"), keepWithNext=True,
    )
    contact = ParagraphStyle("Contact", parent=body, keepWithNext=True)
    section = ParagraphStyle(
        "Section", parent=body, fontName="Arial-Bold", fontSize=12,
        leading=14.4, spaceBefore=9, keepWithNext=True,
    )
    employer = ParagraphStyle(
        "Employer", parent=body, fontName="Arial-Bold", fontSize=11,
        leading=13.25, spaceBefore=6, keepWithNext=True,
    )
    bullet = ParagraphStyle(
        "Bullet", parent=body, leftIndent=36, bulletIndent=18,
        bulletFontName="Arial", bulletFontSize=10.5, spaceAfter=0,
    )
    bullet_styles = {
        "Highlights": ParagraphStyle("Highlights list", parent=bullet, leading=13.3),
        "Technical Skills": ParagraphStyle(
            "Skills list", parent=bullet, fontSize=11, leading=13.3,
        ),
        "Engineering Approach": ParagraphStyle(
            "Approach list", parent=bullet, leading=13.6,
        ),
    }

    heading_styles = {"h1": title, "h2": section, "h3": employer}
    current_section = ""
    heading = None
    in_header = False
    in_list = False
    for token in MarkdownIt("commonmark").parse(markdown):
        if token.type == "heading_open":
            heading = token.tag
            in_header = heading == "h1"
        elif token.type == "heading_close":
            heading = None
        elif token.type == "bullet_list_open":
            in_list = True
        elif token.type == "bullet_list_close":
            in_list = False
        elif token.type == "inline":
            markup = "".join(inline_markup(token.children))
            if heading:
                if heading == "h2":
                    current_section = token.content
                yield Paragraph(markup, heading_styles[heading])
            elif in_header:
                first_line, *remaining = markup.split("<br/>")
                yield Paragraph(first_line, subtitle)
                for line in remaining:
                    yield Paragraph(line, contact)
                in_header = False
            elif in_list:
                style = bullet_styles.get(current_section, bullet)
                yield Paragraph(markup, style, bulletText="\u25cf")
            else:
                yield Paragraph(markup, body)


def main():
    register_fonts()
    output = ROOT / "output" / "pdf" / "davi-a-d-fabbro-cv.pdf"
    output.parent.mkdir(parents=True, exist_ok=True)
    width, height = A4
    frame = Frame(
        MARGIN, MARGIN, width - 2 * MARGIN, height - TOP_MARGIN - MARGIN,
        leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0,
    )
    document = BaseDocTemplate(
        str(output), pagesize=A4, title="Davi Araujo Dal Fabbro",
        author="Davi Araujo Dal Fabbro",
    )
    document.addPageTemplates(PageTemplate("CV", frames=[frame]))
    document.build(list(cv_story((ROOT / "cv.md").read_text(encoding="utf-8"))))
    print(output)


if __name__ == "__main__":
    main()
