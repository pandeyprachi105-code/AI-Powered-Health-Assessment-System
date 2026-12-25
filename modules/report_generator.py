from io import BytesIO
from datetime import datetime
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle
)
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    LongTable,
    TableStyle
)

# ---------------- APPLICATION COLORS ----------------

PRIMARY_COLOR = colors.HexColor("#163A5F")
SECONDARY_COLOR = colors.HexColor("#1976A5")
LIGHT_BACKGROUND = colors.HexColor("#F0F5F9")
TEXT_COLOR = colors.HexColor("#334155")
BORDER_COLOR = colors.HexColor("#D5DEE8")


# ---------------- MEDICAL DISCLAIMER ----------------

DISCLAIMER = (
    "This report provides educational health information only. "
    "It does not diagnose diseases, prescribe treatment, or replace "
    "a qualified healthcare professional. The educational "
    "classification is generated using synthetic illustrative data "
    "and is not clinically validated. For urgent or worsening "
    "health concerns, seek appropriate medical care."
)


# ---------------- HELPER FUNCTION ----------------

def safe_paragraph_text(value):
    """
    Safely convert user-provided text into ReportLab Paragraph text.
    """

    text = escape(str(value))

    # Preserve line breaks in PDF paragraphs.
    text = text.replace("\n", "<br/>")

    return text


# ---------------- PDF FOOTER ----------------

def add_page_footer(canvas, document):

    canvas.saveState()

    page_width, _ = A4

    canvas.setStrokeColor(BORDER_COLOR)
    canvas.setLineWidth(0.6)

    canvas.line(
        45,
        35,
        page_width - 45,
        35
    )

    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#64748B"))

    canvas.drawString(
        45,
        22,
        "AI-Powered Health Assessment & Information System"
    )

    canvas.drawRightString(
        page_width - 45,
        22,
        f"Page {document.page}"
    )

    canvas.restoreState()


# ---------------- PDF REPORT GENERATOR ----------------

def build_report(assessment_data):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=55,
        title="Health Assessment Report",
        author="AI-Powered Health Assessment & Information System"
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=18,
        leading=23,
        textColor=PRIMARY_COLOR,
        alignment=TA_CENTER,
        spaceAfter=8
    )

    subtitle_style = ParagraphStyle(
        "CustomSubtitle",
        parent=styles["Normal"],
        fontSize=10,
        leading=15,
        textColor=SECONDARY_COLOR,
        alignment=TA_CENTER,
        spaceAfter=18
    )

    heading_style = ParagraphStyle(
        "CustomHeading",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=16,
        textColor=SECONDARY_COLOR,
        spaceBefore=12,
        spaceAfter=9,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        "CustomBody",
        parent=styles["Normal"],
        fontSize=9,
        leading=14,
        textColor=TEXT_COLOR,
        alignment=TA_LEFT
    )

    label_style = ParagraphStyle(
        "TableLabel",
        parent=body_style,
        fontName="Helvetica-Bold"
    )

    header_style = ParagraphStyle(
        "TableHeader",
        parent=body_style,
        fontName="Helvetica-Bold",
        textColor=colors.white
    )

    disclaimer_style = ParagraphStyle(
        "DisclaimerStyle",
        parent=body_style,
        fontSize=8.5,
        leading=13,
        textColor=TEXT_COLOR
    )

    elements = []

    # ---------------- REPORT HEADER ----------------

    elements.append(
        Paragraph(
            "AI-Powered Health Assessment",
            title_style
        )
    )

    elements.append(
        Paragraph(
            "&amp; Information System",
            subtitle_style
        )
    )

    elements.append(
        Paragraph(
            "HEALTH ASSESSMENT REPORT",
            ParagraphStyle(
                "ReportHeading",
                parent=styles["Heading2"],
                alignment=TA_CENTER,
                textColor=PRIMARY_COLOR,
                fontSize=12,
                spaceAfter=12
            )
        )
    )

    generated_time = datetime.now().strftime(
        "%d-%m-%Y %H:%M"
    )

    elements.append(
        Paragraph(
            f"<b>Generated on:</b> {generated_time}",
            body_style
        )
    )

    elements.append(Spacer(1, 18))

    # ---------------- ASSESSMENT DETAILS ----------------

    elements.append(
        Paragraph(
            "Assessment Details",
            heading_style
        )
    )

    table_data = [
        [
            Paragraph("Field", header_style),
            Paragraph("Information", header_style)
        ]
    ]

    for key, value in assessment_data.items():

        safe_key = safe_paragraph_text(key)
        safe_value = safe_paragraph_text(value)

        table_data.append([
            Paragraph(safe_key, label_style),
            Paragraph(safe_value, body_style)
        ])

    table = LongTable(
        table_data,
        colWidths=[1.75 * inch, 4.75 * inch],
        repeatRows=1,
        hAlign="LEFT"
    )

    table.setStyle(
        TableStyle([

            # Header formatting
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                SECONDARY_COLOR
            ),

            # Table borders
            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.5,
                BORDER_COLOR
            ),

            # Row backgrounds
            (
                "ROWBACKGROUNDS",
                (0, 1),
                (-1, -1),
                [colors.white, LIGHT_BACKGROUND]
            ),

            # Alignment
            (
                "VALIGN",
                (0, 0),
                (-1, -1),
                "TOP"
            ),

            # Cell padding
            (
                "LEFTPADDING",
                (0, 0),
                (-1, -1),
                10
            ),

            (
                "RIGHTPADDING",
                (0, 0),
                (-1, -1),
                10
            ),

            (
                "TOPPADDING",
                (0, 0),
                (-1, -1),
                10
            ),

            (
                "BOTTOMPADDING",
                (0, 0),
                (-1, -1),
                10
            )

        ])
    )

    elements.append(table)

    elements.append(Spacer(1, 22))

    # ---------------- MEDICAL DISCLAIMER ----------------

    elements.append(
        Paragraph(
            "Medical Disclaimer",
            heading_style
        )
    )

    disclaimer_box = Table(
        [[Paragraph(
            safe_paragraph_text(DISCLAIMER),
            disclaimer_style
        )]],
        colWidths=[6.5 * inch]
    )

    disclaimer_box.setStyle(
        TableStyle([

            (
                "BACKGROUND",
                (0, 0),
                (-1, -1),
                LIGHT_BACKGROUND
            ),

            (
                "BOX",
                (0, 0),
                (-1, -1),
                0.7,
                BORDER_COLOR
            ),

            (
                "LEFTPADDING",
                (0, 0),
                (-1, -1),
                12
            ),

            (
                "RIGHTPADDING",
                (0, 0),
                (-1, -1),
                12
            ),

            (
                "TOPPADDING",
                (0, 0),
                (-1, -1),
                12
            ),

            (
                "BOTTOMPADDING",
                (0, 0),
                (-1, -1),
                12
            )

        ])
    )

    elements.append(disclaimer_box)

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            "Thank you for using our Health Information System.",
            ParagraphStyle(
                "ClosingText",
                parent=body_style,
                alignment=TA_CENTER,
                fontName="Helvetica-Oblique",
                textColor=SECONDARY_COLOR
            )
        )
    )

    # ---------------- BUILD PDF ----------------

    document.build(
        elements,
        onFirstPage=add_page_footer,
        onLaterPages=add_page_footer
    )

    buffer.seek(0)

    return buffer


# ---------------- TEXT REPORT GENERATOR ----------------

def build_text_report(assessment_data):

    generated_time = datetime.now().strftime(
        "%d-%m-%Y %H:%M"
    )

    lines = [

        "AI-POWERED HEALTH ASSESSMENT & INFORMATION SYSTEM",

        "HEALTH ASSESSMENT REPORT",

        "=" * 65,

        f"Generated: {generated_time}",

        "",

        "ASSESSMENT DETAILS",

        "-" * 65

    ]

    for key, value in assessment_data.items():

        lines.append(
            f"{key}: {value}"
        )

    lines.extend([

        "",

        "MEDICAL DISCLAIMER",

        "-" * 65,

        DISCLAIMER,

        "",

        "Thank you for using our Health Information System."

    ])

    return "\n".join(lines)
