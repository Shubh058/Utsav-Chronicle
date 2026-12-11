import os
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch, cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas


class NumberedCanvas(canvas.Canvas):
    """
    Two-pass canvas to dynamically compute and print 'Page X of Y' 
    along with running header on all pages except the title page.
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        if self._pageNumber == 1:
            # Skip running header and footer on Title / Cover Page
            return

        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#4B5563"))

        # Running Header
        self.drawString(54, A4[1] - 36, "Utsav-Chronicle: The Living Indian Cultural & Culinary Almanac")
        self.drawRightString(A4[0] - 54, A4[1] - 36, "Software Requirements Specification (SRS)")
        self.setStrokeColor(colors.HexColor("#D1D5DB"))
        self.setLineWidth(0.5)
        self.line(54, A4[1] - 42, A4[0] - 54, A4[1] - 42)

        # Running Footer
        page_str = f"Page {self._pageNumber} of {page_count}"
        self.drawString(54, 36, "Continuous Assessment 3 • Spring 2026")
        self.drawRightString(A4[0] - 54, 36, page_str)
        self.line(54, 48, A4[0] - 54, 48)

        self.restoreState()


def build_srs_pdf(output_filename="docs/Utsav_Chronicle_SRS_Report.pdf"):
    # Target 54pt (0.75 in) margins
    doc = SimpleDocTemplate(
        output_filename,
        pagesize=A4,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    # Custom Typography Hierarchy
    c_indigo = colors.HexColor("#1E1B4B")
    c_saffron = colors.HexColor("#B45309")
    c_charcoal = colors.HexColor("#1F2937")
    c_light_bg = colors.HexColor("#F9FAFB")
    c_border = colors.HexColor("#E5E7EB")

    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=30,
        textColor=c_indigo,
        alignment=1, # Center
        spaceAfter=8
    )

    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=12,
        leading=16,
        textColor=c_saffron,
        alignment=1,
        spaceAfter=20
    )

    meta_label = ParagraphStyle(
        'MetaLabel',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=14,
        textColor=c_indigo
    )

    meta_val = ParagraphStyle(
        'MetaVal',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=c_charcoal
    )

    h1_style = ParagraphStyle(
        'Heading1_Custom',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=c_indigo,
        spaceBefore=14,
        spaceAfter=6,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'Heading2_Custom',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=15,
        textColor=c_saffron,
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )

    h3_style = ParagraphStyle(
        'Heading3_Custom',
        parent=styles['Heading3'],
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=13,
        textColor=c_indigo,
        spaceBefore=8,
        spaceAfter=3,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body_Custom',
        parent=styles['BodyText'],
        fontName='Helvetica',
        fontSize=8.8,
        leading=12.5,
        textColor=c_charcoal,
        spaceAfter=6
    )

    bullet_style = ParagraphStyle(
        'Bullet_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.8,
        leading=12,
        textColor=c_charcoal,
        leftIndent=14,
        spaceAfter=3
    )

    code_style = ParagraphStyle(
        'Code_Custom',
        parent=styles['Code'],
        fontName='Courier',
        fontSize=7.2,
        leading=9.5,
        textColor=colors.HexColor("#111827"),
        backColor=colors.HexColor("#F3F4F6"),
        borderPadding=6,
        spaceBefore=4,
        spaceAfter=6
    )

    table_header_style = ParagraphStyle(
        'THStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11,
        textColor=colors.white,
        alignment=0
    )

    table_cell_style = ParagraphStyle(
        'TDStyle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=10.5,
        textColor=c_charcoal
    )

    table_cell_bold = ParagraphStyle(
        'TDBoldStyle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=10.5,
        textColor=c_indigo
    )

    box_note_style = ParagraphStyle(
        'BoxNote',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8.2,
        leading=11.5,
        textColor=colors.HexColor("#4B5563")
    )

    story = []

    # =========================================================================
    # COVER / TITLE PAGE
    # =========================================================================
    story.append(Spacer(1, 40))
    story.append(Paragraph("UTSAV-CHRONICLE", title_style))
    story.append(Paragraph("The Living Indian Cultural & Culinary Almanac", subtitle_style))
    story.append(Spacer(1, 15))

    badge_table = Table(
        [[Paragraph("<b>SOFTWARE REQUIREMENTS SPECIFICATION (SRS)</b>", ParagraphStyle('Badge', fontName='Helvetica-Bold', fontSize=10, textColor=c_indigo, alignment=1))]],
        colWidths=[480]
    )
    badge_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#FEF3C7")),
        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor("#F59E0B")),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(badge_table)
    story.append(Spacer(1, 40))

    meta_data = [
        [Paragraph("Project Name:", meta_label), Paragraph("<b>Utsav-Chronicle: The Living Indian Cultural &amp; Culinary Almanac</b>", meta_val)],
        [Paragraph("Course Code:", meta_label), Paragraph("<b>INT253</b>", meta_val)],
        [Paragraph("Course Name:", meta_label), Paragraph("<b>WEB DEVELOPMENT IN PYTHON USING DJANGO</b>", meta_val)],
        [Paragraph("Student Name:", meta_label), Paragraph("<b>Akshay Pratap Pandey</b>", meta_val)],
        [Paragraph("Registration Number:", meta_label), Paragraph("<b>12310370</b>", meta_val)],
        [Paragraph("Submission Evaluation:", meta_label), Paragraph("Continuous Assessment 3 (CA3)", meta_val)],
        [Paragraph("Academic Term:", meta_label), Paragraph("Spring 2026", meta_val)],
        [Paragraph("Faculty / Department:", meta_label), Paragraph("School of Computer Science &amp; Engineering", meta_val)],
    ]
    meta_table = Table(meta_data, colWidths=[150, 330])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#FDFBF7")),
        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor("#E5E7EB")),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#F3F4F6")),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LEFTPADDING', (0, 0), (-1, -1), 12),
        ('RIGHTPADDING', (0, 0), (-1, -1), 12),
    ]))
    story.append(meta_table)

    story.append(Spacer(1, 60))
    notice_text = "<b>Academic Integrity &amp; Capstone Notice:</b> This Software Requirements Specification (SRS) document details the architectural, functional, and non-functional specifications of the Utsav-Chronicle web application. Developed in Python and Django with an un-compiled, zero-build frontend architecture."
    story.append(Paragraph(notice_text, box_note_style))

    story.append(PageBreak())

    # =========================================================================
    # REVISION HISTORY & TABLE OF CONTENTS
    # =========================================================================
    story.append(Paragraph("Revision History", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_saffron, spaceBefore=2, spaceAfter=8))

    rev_data = [
        [Paragraph("Date", table_header_style), Paragraph("Version", table_header_style), Paragraph("Description", table_header_style), Paragraph("Author(s)", table_header_style)],
        [Paragraph("15-Jan-2026", table_cell_style), Paragraph("1.0.0", table_cell_bold), Paragraph("Initial System Requirements Identification &amp; Conceptual Taxonomy", table_cell_style), Paragraph("Akshay Pratap Pandey", table_cell_style)],
        [Paragraph("02-Feb-2026", table_cell_style), Paragraph("1.1.0", table_cell_bold), Paragraph("Functional Specs for Ritual Logic &amp; Kitchen Portion Scaler", table_cell_style), Paragraph("Akshay Pratap Pandey", table_cell_style)],
        [Paragraph("18-Feb-2026", table_cell_style), Paragraph("1.2.0", table_cell_bold), Paragraph("Non-Functional Requirements &amp; REST JSON API Endpoints Specs", table_cell_style), Paragraph("Akshay Pratap Pandey", table_cell_style)],
        [Paragraph("21-Nov-2026", table_cell_style), Paragraph("2.0.0", table_cell_bold), Paragraph("Final Comprehensive SRS Document for CA3 Evaluation", table_cell_style), Paragraph("Akshay Pratap Pandey", table_cell_style)],
    ]
    rev_table = Table(rev_data, colWidths=[70, 50, 240, 120])
    rev_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_indigo),
        ('BOX', (0, 0), (-1, -1), 1, c_border),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(rev_table)
    story.append(Spacer(1, 14))

    story.append(Paragraph("Table of Contents", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_saffron, spaceBefore=2, spaceAfter=8))

    toc_items = [
        ("1. Introduction", "1.1 Purpose, 1.2 Scope, 1.3 Definitions, 1.4 References, 1.5 Overview"),
        ("2. General Description", "2.1 Perspective, 2.2 Functions, 2.3 User Characteristics, 2.4 Constraints, 2.5 Assumptions"),
        ("3. Specific Requirements", "3.1 External Interfaces, 3.2 Functional Requirements (3.2.1 - 3.2.7), 3.5 Non-Functional"),
        ("4. Analysis Models", "4.1 Data Flow Diagrams (DFD Level 0, Level 1, Level 2 Decomposition)"),
        ("5. Repository & Deployment Links", "5.0 GitHub Repository, 6.0 Live Deployed URL"),
        ("7. Verification Proofs", "7.0 Approval, 8.0 Location, 9.0 Transaction ID, 10.0 Email, 11.0 GST Details"),
        ("A. Appendices", "A.1 Relational Schema & Entity Mapping, A.2 Vedic Shad-Ritu Almanac Reference"),
    ]
    toc_data = [[Paragraph(f"<b>{t[0]}</b>", table_cell_bold), Paragraph(t[1], table_cell_style)] for t in toc_items]
    toc_table = Table(toc_data, colWidths=[150, 330])
    toc_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), c_light_bg),
        ('BOX', (0, 0), (-1, -1), 1, c_border),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(toc_table)

    story.append(PageBreak())

    # =========================================================================
    # 1. INTRODUCTION
    # =========================================================================
    story.append(Paragraph("1. Introduction", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_saffron, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph("1.1 Purpose", h2_style))
    story.append(Paragraph(
        "The purpose of this Software Requirements Specification (SRS) document is to establish a rigorous, unambiguous, and verifiable specification for <b>'Utsav-Chronicle: The Living Indian Cultural & Culinary Almanac.'</b> The system serves as an advanced digital humanities repository that links sacred Indian festivities to their underlying astronomical cycles, empirical Ayurvedic logic, and traditional heirloom kitchen chemistry. The intended audience includes academic evaluators, software engineering instructors, full-stack developers, and cultural anthropology researchers.",
        body_style
    ))

    story.append(Paragraph("1.2 Scope", h2_style))
    story.append(Paragraph(
        "<b>Product Name:</b> Utsav-Chronicle<br/>"
        "<b>Product Nature:</b> Full-Stack Web Application, Cultural Repository, and Interactive Culinary Scaler.<br/>"
        "<b>Functional Scope:</b><br/>"
        "• Catalog hyper-local Indian festivals across 6 Vedic Ritus (Vasanta, Grishma, Varsha, Sharad, Hemanta, Shishira) and 6 Cultural Zones.<br/>"
        "• Decouple ritual ceremonies into a dual-perspective <b>'Lore vs. Logic'</b> switcher articulating mythological narrative versus empirical Ayurvedic, circadian, and ecological logic.<br/>"
        "• Scale authentic heirloom recipes dynamically between 1x to 10x serving portions with real-time browser-based ingredient recalculations and interactive preparation checklists.<br/>"
        "• Provide a multi-state <b>Parallel Traditions Comparator</b> grouping simultaneous celebrations (e.g., Pongal in Tamil Nadu, Magh Bihu in Assam, Lohri in Punjab, and Uttarayan in Gujarat).<br/>"
        "• Provide an authenticated <b>Community Heritage Capsule</b> crowdsourcing system with asynchronous AJAX Diya (Upvote) tokens and administrative curation.<br/>"
        "• Deliver quantitative data visualization across seasonality, geographic representation, and dietary tags via Chart.js.<br/>"
        "<b>Excluded Scope:</b> The system does not conduct e-commerce transactions for puja articles, commercial food ordering, or individualized astrological horoscope casting.",
        body_style
    ))

    story.append(Paragraph("1.3 Definitions, Acronyms, and Abbreviations", h2_style))
    defs = [
        ("SRS", "Software Requirements Specification (IEEE Std 830-1998 standard format)."),
        ("Ritu", "Vedic division of the annual solar-lunar transit into six distinct 2-month seasons (Shad-Ritu)."),
        ("Uttarayana", "The 6-month northward transit of the sun commencing on the Winter Solstice (Makara Sankranti)."),
        ("Sattvic", "Yogic dietary categorization composed of pure, non-stimulating, easily digestible seasonal produce."),
        ("Diya", "Traditional earthen oil lamp; used here as an asynchronous gamified appreciation/upvote token."),
        ("ORM", "Object-Relational Mapping (Django ORM for SQLite/PostgreSQL)."),
        ("DFD", "Data Flow Diagram."),
    ]
    def_data = [[Paragraph(d[0], table_cell_bold), Paragraph(d[1], table_cell_style)] for d in defs]
    def_table = Table(def_data, colWidths=[90, 390])
    def_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), c_light_bg),
        ('BOX', (0, 0), (-1, -1), 0.5, c_border),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ]))
    story.append(def_table)
    story.append(Spacer(1, 6))

    story.append(Paragraph("1.4 References", h2_style))
    story.append(Paragraph(
        "1. IEEE Std 830-1998, <i>IEEE Recommended Practice for Software Requirements Specifications</i>.<br/>"
        "2. Django Software Foundation, <i>Django 6.1 Documentation: Object-Relational Mapper, Generic Views, and Signal Dispatchers</i>, 2025.<br/>"
        "3. Charaka Samhita, <i>Sutrasthana Chapter 6: Ritucharya (Seasonal Regimen & Bio-rhythms)</i>, Chaukhambha Orientalia.<br/>"
        "4. Indian National Science Academy (INSA), <i>History of Science in India: Astronomy and Agronomy</i>, New Delhi.<br/>"
        "5. Tailwind Labs, <i>Tailwind CSS Documentation: Utility-First Presentation Engine</i>.",
        body_style
    ))

    story.append(Paragraph("1.5 Overview", h2_style))
    story.append(Paragraph(
        "The remainder of this document outlines general product factors (Section 2), external interfaces and functional requirement decompositions with input/processing/output matrices (Section 3), structural Data Flow Diagrams (Section 4), and project repository/verification proofs (Sections 5 to 11).",
        body_style
    ))

    # =========================================================================
    # 2. GENERAL DESCRIPTION
    # =========================================================================
    story.append(Paragraph("2. General Description", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_saffron, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph("2.1 Product Perspective", h2_style))
    story.append(Paragraph(
        "Utsav-Chronicle operates as an autonomous, self-contained web platform. It establishes a multi-tiered architecture linking a modern browser client (HTML5, Tailwind CSS, Alpine.js, Chart.js) to a Python/Django application tier backed by a relational database engine. Unlike static encyclopedias, cultural data points in Utsav-Chronicle are modeled as relational entities bound to geographical polygons, solar-lunar markers, and biochemical nutritional properties.",
        body_style
    ))

    story.append(Paragraph("2.2 Product Functions", h2_style))
    p_funcs = [
        "<b>Multi-Faceted Regional & Seasonal Filtering:</b> Query optimization across Cultural Zones, Vedic Ritus, and Harvest Tags.",
        "<b>Dual-Perspective Ritual Engine:</b> Client-side toggling between Sacred Mythological Lore and Ayurvedic/Ecological Logic.",
        "<b>Dynamic Kitchen Portion Scaler:</b> Real-time arithmetic recalculation of recipe ingredient quantities for 1 to 24 servings.",
        "<b>Parallel Traditions Multi-State Matrix:</b> Side-by-side comparative grid contrasting 4 simultaneous harvest traditions.",
        "<b>Community Tradition Crowdsourcing:</b> Secure submission form for unlisted village customs with photo upload validation.",
        "<b>Asynchronous Diya Upvoting:</b> Zero-reload AJAX upvoting with visual feedback and CSRF protection.",
        "<b>Cultural Analytics Engine:</b> Chart.js visualization of seasonal, geographic, and dietary distributions.",
        "<b>Administrative Curatorial Portal:</b> Stacked/Tabular inlines and batch verification actions.",
    ]
    for pf in p_funcs:
        story.append(Paragraph(f"• {pf}", bullet_style))

    story.append(Paragraph("2.3 User Characteristics", h2_style))
    story.append(Paragraph(
        "<b>1. Public Visitor / Student:</b> Accesses dashboard, reads decoupled lore/logic steps, scales recipes, and studies comparative matrices.<br/>"
        "<b>2. Community Contributor (Authenticated):</b> Submits oral family lore, uploads images, tracks verification status, and lights Diyas.<br/>"
        "<b>3. Cultural Curator / Instructor (Admin):</b> Manages taxonomy, batch-approves pending submissions, and reviews system analytics.",
        body_style
    ))

    story.append(Paragraph("2.4 General Constraints", h2_style))
    story.append(Paragraph(
        "• <b>Zero-Build Frontend:</b> Utilizes CDN-delivered Tailwind CSS and Alpine.js to eliminate npm build compilation requirements.<br/>"
        "• <b>Relational Integrity:</b> Foreign Keys, Many-to-Many junction tables, and slug generation signals prevent orphan records.<br/>"
        "• <b>Evaluation Portability:</b> Requires only standard Python and SQLite, running cross-platform on macOS, Linux, and Windows.",
        body_style
    ))

    story.append(Paragraph("2.5 Assumptions and Dependencies", h2_style))
    story.append(Paragraph(
        "Assumes Python 3.10+ runtime with Django 5.x/6.x and Pillow 10.x+. Initial browser page load requires network connectivity to fetch CDN libraries; core business logic, ORM transactions, and database operations execute entirely offline.",
        body_style
    ))

    story.append(PageBreak())

    # =========================================================================
    # 3. SPECIFIC REQUIREMENTS
    # =========================================================================
    story.append(Paragraph("3. Specific Requirements", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_saffron, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph("3.1 External Interface Requirements", h2_style))
    story.append(Paragraph(
        "<b>3.1.1 User Interfaces:</b> Editorial manuscript aesthetic with deep indigo (#1E1B4B), warm saffron (#B45309), and parchment backgrounds. Responsive across mobile (375px+), tablet (768px+), and desktop (1024px+).<br/>"
        "<b>3.1.2 Hardware Interfaces:</b> Server: minimum 512 MB RAM, 500 MB disk. Client: standard display rendering 32-bit color.<br/>"
        "<b>3.1.3 Software Interfaces:</b> OS: macOS, Linux, Windows 10/11. Database: SQLite 3.35+ or PostgreSQL 14+. Graphic processing via Pillow.<br/>"
        "<b>3.1.4 Communications Interfaces:</b> HTTP/1.1, HTTP/2, HTTPS. REST JSON data exchange for APIs and AJAX endpoints.",
        body_style
    ))

    story.append(Paragraph("3.2 Functional Requirements", h2_style))

    # Feature 3.2.1
    story.append(Paragraph("3.2.1 Cultural Almanac Dashboard & Dynamic Multi-Faceted Filtering", h3_style))
    f1_data = [
        [Paragraph("Subsystem:", table_cell_bold), Paragraph("Almanac Home Discovery & Multi-Parameter Filter Engine", table_cell_style)],
        [Paragraph("Inputs:", table_cell_bold), Paragraph("GET query parameters: <code>q</code> (search string), <code>zone</code> (cultural zone slug), <code>ritu</code> (season code), <code>cluster</code> (harvest cluster tag).", table_cell_style)],
        [Paragraph("Processing:", table_cell_bold), Paragraph("Views controller executes custom <code>FestivalQuerySet</code> methods (<code>by_zone</code>, <code>by_ritu</code>, <code>by_cluster</code>, <code>search</code>) with optimized <code>select_related</code> and <code>prefetch_related</code> joins.", table_cell_style)],
        [Paragraph("Outputs:", table_cell_bold), Paragraph("Rendered <code>home.html</code> template with filtered festival cards, dynamic counters, seasonal spotlight, and active filter tags.", table_cell_style)],
        [Paragraph("Error Handling:", table_cell_bold), Paragraph("Empty result sets render a structured empty-state with a single-click filter reset action.", table_cell_style)],
    ]
    f1_t = Table(f1_data, colWidths=[90, 390])
    f1_t.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), c_light_bg), ('BOX', (0,0), (-1,-1), 0.5, c_border), ('INNERGRID', (0,0), (-1,-1), 0.5, c_border), ('TOPPADDING', (0,0), (-1,-1), 3), ('BOTTOMPADDING', (0,0), (-1,-1), 3)]))
    story.append(f1_t)
    story.append(Spacer(1, 4))

    # Feature 3.2.2
    story.append(Paragraph("3.2.2 Dual-Perspective 'Lore vs. Logic' Ritual Decoupling Engine", h3_style))
    f2_data = [
        [Paragraph("Subsystem:", table_cell_bold), Paragraph("Procedural Ceremony Decoupling Engine", table_cell_style)],
        [Paragraph("Inputs:", table_cell_bold), Paragraph("Festival slug via URL path; client-side button clicks on global or card-level perspective toggles.", table_cell_style)],
        [Paragraph("Processing:", table_cell_bold), Paragraph("Backend retrieves ordered <code>RitualStep</code> records. Frontend JavaScript (<code>main.js</code>) dynamically manipulates CSS visibility classes between <code>section-lore</code> and <code>section-logic</code> without network round-trips.", table_cell_style)],
        [Paragraph("Outputs:", table_cell_bold), Paragraph("Synchronized dual view, mythological lore only, or scientific/ecological logic only.", table_cell_style)],
        [Paragraph("Error Handling:", table_cell_bold), Paragraph("Invalid festival slugs return standard HTTP 404 responses.", table_cell_style)],
    ]
    f2_t = Table(f2_data, colWidths=[90, 390])
    f2_t.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), c_light_bg), ('BOX', (0,0), (-1,-1), 0.5, c_border), ('INNERGRID', (0,0), (-1,-1), 0.5, c_border), ('TOPPADDING', (0,0), (-1,-1), 3), ('BOTTOMPADDING', (0,0), (-1,-1), 3)]))
    story.append(f2_t)
    story.append(Spacer(1, 4))

    # Feature 3.2.3
    story.append(Paragraph("3.2.3 Linked Heirloom Kitchen & Interactive Serving Size Scaler", h3_style))
    f3_data = [
        [Paragraph("Subsystem:", table_cell_bold), Paragraph("Ceremonial Culinary Portion Scaler & Prep Checklist", table_cell_style)],
        [Paragraph("Inputs:", table_cell_bold), Paragraph("Base serving size from <code>HeirloomRecipe</code>; user target serving count (1 to 24) via preset multipliers (2x, 4x, 6x, 8x) or steppers; ingredient checkbox clicks.", table_cell_style)],
        [Paragraph("Processing:", table_cell_bold), Paragraph("JS computes scaling factor = Target / Base. Base ingredient quantities (<code>data-base-qty</code>) are multiplied, rounded to 1 decimal place, and animated with CSS pulse effects.", table_cell_style)],
        [Paragraph("Outputs:", table_cell_bold), Paragraph("Updated DOM ingredient measurements and strikethrough styling on checked preparation items.", table_cell_style)],
        [Paragraph("Error Handling:", table_cell_bold), Paragraph("Values are strictly bounded between 1 and 24 to prevent calculation overflow.", table_cell_style)],
    ]
    f3_t = Table(f3_data, colWidths=[90, 390])
    f3_t.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), c_light_bg), ('BOX', (0,0), (-1,-1), 0.5, c_border), ('INNERGRID', (0,0), (-1,-1), 0.5, c_border), ('TOPPADDING', (0,0), (-1,-1), 3), ('BOTTOMPADDING', (0,0), (-1,-1), 3)]))
    story.append(f3_t)
    story.append(Spacer(1, 4))

    # Feature 3.2.4
    story.append(Paragraph("3.2.4 'Parallel Traditions' Multi-State Solar/Harvest Comparator", h3_style))
    f4_data = [
        [Paragraph("Subsystem:", table_cell_bold), Paragraph("Multi-Column Comparative Anthropology Matrix", table_cell_style)],
        [Paragraph("Inputs:", table_cell_bold), Paragraph("Harvest cluster tag (e.g., 'Winter Solstice Harvest') or comma-separated festival IDs.", table_cell_style)],
        [Paragraph("Processing:", table_cell_bold), Paragraph("Queries parallel festivals across states; generates an 8-row alignment matrix comparing timing, lore, fire/sun rites, scientific rationale, attire, folk arts, and ceremonial foods.", table_cell_style)],
        [Paragraph("Outputs:", table_cell_bold), Paragraph("Side-by-side comparative matrix table with sticky column headers.", table_cell_style)],
        [Paragraph("Error Handling:", table_cell_bold), Paragraph("Client-side validation requires a minimum selection of 2 festivals for custom comparisons.", table_cell_style)],
    ]
    f4_t = Table(f4_data, colWidths=[90, 390])
    f4_t.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), c_light_bg), ('BOX', (0,0), (-1,-1), 0.5, c_border), ('INNERGRID', (0,0), (-1,-1), 0.5, c_border), ('TOPPADDING', (0,0), (-1,-1), 3), ('BOTTOMPADDING', (0,0), (-1,-1), 3)]))
    story.append(f4_t)
    story.append(Spacer(1, 4))

    # Feature 3.2.5
    story.append(Paragraph("3.2.5 Community Heritage Capsules & Asynchronous Diya (Upvote) Preservation", h3_style))
    f5_data = [
        [Paragraph("Subsystem:", table_cell_bold), Paragraph("Crowdsourced Tradition Intake & Diya Appreciation Subsystem", table_cell_style)],
        [Paragraph("Inputs:", table_cell_bold), Paragraph("ModelForm submission (title, festival, village, state, narrative, photo); AJAX POST to <code>/api/capsule/&lt;id&gt;/upvote/</code>.", table_cell_style)],
        [Paragraph("Processing:", table_cell_bold), Paragraph("Validates CSRF and authentication; toggles user presence in Many-to-Many upvote table; computes total; returns JSON <code>{status, upvoted, upvote_count}</code>.", table_cell_style)],
        [Paragraph("Outputs:", table_cell_bold), Paragraph("Instant counter increment with glowing animation; success/warning toast notifications.", table_cell_style)],
        [Paragraph("Error Handling:", table_cell_bold), Paragraph("Unauthenticated upvote calls return HTTP 401 with a redirect notification to the login portal.", table_cell_style)],
    ]
    f5_t = Table(f5_data, colWidths=[90, 390])
    f5_t.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), c_light_bg), ('BOX', (0,0), (-1,-1), 0.5, c_border), ('INNERGRID', (0,0), (-1,-1), 0.5, c_border), ('TOPPADDING', (0,0), (-1,-1), 3), ('BOTTOMPADDING', (0,0), (-1,-1), 3)]))
    story.append(f5_t)
    story.append(Spacer(1, 4))

    # Feature 3.2.6 & 3.2.7
    story.append(Paragraph("3.2.6 Quantitative Cultural Heritage Analytics & Visualizer", h3_style))
    story.append(Paragraph("Aggregates festival counts per Ritu, cultural zone distributions, dietary recipe categories, and cluster alignments into serialized JSON payloads powering Chart.js Polar Area, Doughnut, and Bar charts.", body_style))

    story.append(Paragraph("3.2.7 Administrative Moderation & Batch Verification Management", h3_style))
    story.append(Paragraph("Provides Django Admin inlines for hierarchical editing and a bulk action to <code>Approve & Verify Selected Community Capsules</code>, instantly updating public visibility flags.", body_style))

    story.append(Paragraph("3.5 Non-Functional Requirements", h2_style))
    nfr_items = [
        ("3.5.1 Performance", "Server response latency < 200 ms on standard requests; client-side scaling/toggles execute at 60 FPS (< 16 ms); AJAX upvotes resolve in < 150 ms."),
        ("3.5.2 Reliability", "Strict referential integrity via Foreign Key cascades and pre-save slug generation signals; graceful SVG mandala fallbacks when media is missing."),
        ("3.5.3 Availability", "99.9% availability architecture compatible with WSGI/ASGI application gateways (Gunicorn/Nginx)."),
        ("3.5.4 Security", "CSRF token validation on all POST requests; SQL injection prevention via Django ORM parameterized queries; PBKDF2 password hashing; auto-escaped XSS prevention."),
        ("3.5.5 Maintainability", "Modular Django app structure with automated management commands (<code>seed_heritage</code>) for complete database reconstitution in under 5 seconds."),
        ("3.5.6 Portability", "Zero-build frontend dependencies; cross-platform execution on macOS, Linux, and Windows with SQLite or PostgreSQL."),
    ]
    nfr_data = [[Paragraph(n[0], table_cell_bold), Paragraph(n[1], table_cell_style)] for n in nfr_items]
    nfr_t = Table(nfr_data, colWidths=[110, 370])
    nfr_t.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), c_light_bg), ('BOX', (0,0), (-1,-1), 0.5, c_border), ('INNERGRID', (0,0), (-1,-1), 0.5, c_border), ('TOPPADDING', (0,0), (-1,-1), 3), ('BOTTOMPADDING', (0,0), (-1,-1), 3)]))
    story.append(nfr_t)

    story.append(Paragraph("3.7 Design Constraints & 3.9 Other Requirements", h2_style))
    story.append(Paragraph("Strict adherence to Django 5.x/6.x architectural idioms, zero Node.js build tools, and full cultural fidelity regarding Sanskrit/regional nomenclature and astronomical markers.", body_style))

    story.append(PageBreak())

    # =========================================================================
    # 4. ANALYSIS MODELS (DFD)
    # =========================================================================
    story.append(Paragraph("4. Analysis Models", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_saffron, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph("4.1 Data Flow Diagrams (DFD)", h2_style))
    story.append(Paragraph("<b>4.1.1 DFD Level 0: Context Analysis Diagram</b><br/>Depicts the system boundary, external human entities, and overarching information exchange channels:", body_style))

    dfd0_text = (
        "+---------------------------------------------------------------------+\n"
        "|                           PUBLIC VISITOR                            |\n"
        "+-------------------+---------------------------------------------+---+\n"
        "                    |                                             ^\n"
        "                    | 1. Query Filters (Zone, Ritu, Q)            | 2. HTML Views,\n"
        "                    |    Serving Multipliers (2x..10x)            |    Scaled Recipes,\n"
        "                    v                                             |    Comparison Matrix\n"
        "+-------------------+---------------------------------------------+---+\n"
        "|                                                                     |\n"
        "|             0.0 UTSAV-CHRONICLE LIVING ALMANAC SYSTEM               |\n"
        "|                                                                     |\n"
        "+-------------------+---------------------------------------------+---+\n"
        "                    ^                                             ^\n"
        "                    | 3. Auth Credentials, Lore Form,             | 5. Curation Signals,\n"
        "                    |    Diya (Upvote) Action                     |    Batch Approvals\n"
        "                    v                                             v\n"
        "+-------------------+-------------------+   +---------------------+---+\n"
        "|       COMMUNITY CONTRIBUTOR           |   |   CURATOR / ADMINISTRATOR |\n"
        "+---------------------------------------+   +-------------------------+"
    )
    story.append(Paragraph(dfd0_text.replace(" ", "&nbsp;").replace("\n", "<br/>"), code_style))

    story.append(Paragraph("<b>4.1.2 DFD Level 1: Subsystem Functional Decomposition</b><br/>Decomposes the core system into seven discrete computational processes and relational data stores:", body_style))

    dfd1_text = (
        "                        +-------------------+\n"
        "                        |   PUBLIC VISITOR  |\n"
        "                        +---+-----------+---+\n"
        "                            |           |\n"
        "            +---------------+           +---------------+\n"
        "            |                                           |\n"
        "            v                                           v\n"
        "   +--------+---------+                        +--------+---------+\n"
        "   | 1.0 Almanac      |                        | 2.0 Ritual       |\n"
        "   | Filter Engine    |                        | Decoupling Engine|\n"
        "   +--------+---------+                        +--------+---------+\n"
        "            |                                           |\n"
        "            | Fetch Festivals                           | Fetch Steps\n"
        "            v                                           v\n"
        "   +--------+-------------------------------------------+---------+\n"
        "   |                    RELATIONAL DATA STORE                     |\n"
        "   |   [CulturalZones]  [IndianStates]   [Festivals]   [Rituals]  |\n"
        "   |   [HeirloomRecipes][Ingredients]    [Capsules]    [Users]    |\n"
        "   +--------+-----------------------------------+-----------------+\n"
        "            ^                                   ^\n"
        "            |                                   |\n"
        "            v                                   v\n"
        "   +--------+---------+                        +--------+---------+\n"
        "   | 3.0 Kitchen      |                        | 5.0 Diya Upvote  |\n"
        "   | Portion Scaler   |                        | & Capsule Intake |\n"
        "   +------------------+                        +--------+---------+\n"
        "                                                        ^\n"
        "                                                        |\n"
        "                                               +--------+---------+\n"
        "                                               |   CONTRIBUTOR    |\n"
        "                                               +------------------+"
    )
    story.append(Paragraph(dfd1_text.replace(" ", "&nbsp;").replace("\n", "<br/>"), code_style))

    story.append(Paragraph("<b>4.1.3 DFD Level 2: Subsystem Decomposition (Capsule & Diya Upvote Processing)</b>", body_style))
    dfd2_text = (
        "[User Event] ---> 5.1 CSRF & Session Gate ---> [Verified] ---> 5.2 Request Router\n"
        "                                                                       |\n"
        "              +--------------------------------------------------------+\n"
        "              |                                                        |\n"
        "              v                                                        v\n"
        "    [Capsule Form Intake]                                      [Diya Upvote POST]\n"
        "              |                                                        |\n"
        "              v                                                        v\n"
        "   5.3 Photo Handling & Clean()                              5.4 Check User Upvote State\n"
        "              |                                                        |\n"
        "              v                                                        v\n"
        "   5.5 Save (is_verified=False)                              5.6 Atomic Toggle M2M Entry\n"
        "              |                                                        |\n"
        "              v                                                        v\n"
        "   5.7 Post-Save Signal Trigger                              5.7 Return JSON {count, upvoted}\n"
        "              |                                                        |\n"
        "              v                                                        v\n"
        "      [Database Write]                                           [DOM Dynamic Update]"
    )
    story.append(Paragraph(dfd2_text.replace(" ", "&nbsp;").replace("\n", "<br/>"), code_style))

    story.append(PageBreak())

    # =========================================================================
    # 5 TO 11: REPOSITORY, DEPLOYMENT & CLIENT PROOFS
    # =========================================================================
    story.append(Paragraph("5. Project Links & Verification Documentation", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_saffron, spaceBefore=2, spaceAfter=8))

    links_proofs = [
        ("5. GitHub Link", "[https://github.com/your-username/utsav-chronicle]"),
        ("6. Deployed Link", "[https://utsav-chronicle.vercel.app or https://utsav-chronicle.pythonanywhere.com]"),
        ("7. Client Approval Proof", "[ATTACH CLIENT APPROVAL LETTER / COURSE INSTRUCTOR EVALUATION APPROVAL SLIP]"),
        ("8. Client Location Proof", "[ATTACH CLIENT / INSTITUTION GEO-LOCATION PIN OR CAMPUS ADDRESS]"),
        ("9. Transaction ID Proof", "[ATTACH CLOUD HOSTING / DOMAIN REGISTRATION TRANSACTION ID OR 'N/A - ACADEMIC PROJECT']"),
        ("10. Email Acknowledgement", "[ATTACH SCREENSHOT OF OFFICIAL FACULTY / CLIENT SUBMISSION ACKNOWLEDGEMENT EMAIL]"),
        ("11. GST No.", "[ENTER REGISTERED GST NUMBER OR SPECIFY 'N/A - NON-COMMERCIAL ACADEMIC REPOSITORY']"),
    ]

    for title, val in links_proofs:
        story.append(Paragraph(title, h2_style))
        box_data = [[Paragraph(f"<b>Documentation Reference:</b> {val}", table_cell_style)]]
        box_table = Table(box_data, colWidths=[480])
        box_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), c_light_bg),
            ('BOX', (0,0), (-1,-1), 1, c_border),
            ('TOPPADDING', (0,0), (-1,-1), 6),
            ('BOTTOMPADDING', (0,0), (-1,-1), 6),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
        ]))
        story.append(box_table)
        story.append(Spacer(1, 4))

    story.append(Spacer(1, 10))

    # =========================================================================
    # APPENDICES
    # =========================================================================
    story.append(Paragraph("A. Appendices", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_saffron, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph("A.1 Appendix 1: Relational Data Schema & Entity Mapping", h2_style))
    schema_rows = [
        [Paragraph("Entity", table_header_style), Paragraph("Fields & Types", table_header_style), Paragraph("Cardinality & Relations", table_header_style)],
        [Paragraph("CulturalZone", table_cell_bold), Paragraph("name, slug, description, climate_profile, color_code, icon_name", table_cell_style), Paragraph("One-to-Many with IndianState", table_cell_style)],
        [Paragraph("IndianState", table_cell_bold), Paragraph("name, slug, capital, primary_languages, svg_map_identifier, traditional_art_form", table_cell_style), Paragraph("Many-to-One with CulturalZone; Many-to-Many with Festival", table_cell_style)],
        [Paragraph("Festival", table_cell_bold), Paragraph("name, slug, ritu, lunar_solar_timing, harvest_cluster_tag, summary, mythological_origin, ecological_logic, attire, art_form, featured", table_cell_style), Paragraph("Many-to-Many with IndianState; One-to-Many with RitualStep, Recipe, Capsule", table_cell_style)],
        [Paragraph("RitualStep", table_cell_bold), Paragraph("step_order, ritual_title, time_of_day, description, symbolic_meaning, scientific_ayurvedic_rationale", table_cell_style), Paragraph("Many-to-One with Festival", table_cell_style)],
        [Paragraph("HeirloomRecipe", table_cell_bold), Paragraph("dish_name, slug, region, prep_time, cooking_time, dietary_tag, cultural_story, ayurvedic_benefit, serving_base, cooking_vessel", table_cell_style), Paragraph("Many-to-One with Festival; One-to-Many with RecipeIngredient", table_cell_style)],
        [Paragraph("RecipeIngredient", table_cell_bold), Paragraph("ingredient_name, base_quantity (float), unit, traditional_note", table_cell_style), Paragraph("Many-to-One with HeirloomRecipe", table_cell_style)],
        [Paragraph("CommunityCapsule", table_cell_bold), Paragraph("title, village_town_name, family_tradition_story, photo, is_verified, created_at", table_cell_style), Paragraph("Many-to-One with User, IndianState; Many-to-Many with User (upvotes)", table_cell_style)],
    ]
    schema_t = Table(schema_rows, colWidths=[90, 240, 150])
    schema_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_indigo),
        ('BOX', (0,0), (-1,-1), 1, c_border),
        ('INNERGRID', (0,0), (-1,-1), 0.5, c_border),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(schema_t)
    story.append(Spacer(1, 10))

    story.append(Paragraph("A.2 Appendix 2: Vedic Shad-Ritu Almanac Mapping", h2_style))
    ritu_rows = [
        [Paragraph("Vedic Ritu", table_header_style), Paragraph("Calendar Months", table_header_style), Paragraph("Solar-Lunar Markers", table_header_style), Paragraph("Cataloged Core Traditions", table_header_style)],
        [Paragraph("Vasanta (Spring)", table_cell_bold), Paragraph("Mid-Mar to Mid-May", table_cell_style), Paragraph("Chaitra-Vaishakha; Vernal Equinox", table_cell_style), Paragraph("Vernal New Year Traditions", table_cell_style)],
        [Paragraph("Grishma (Summer)", table_cell_bold), Paragraph("Mid-May to Mid-Jul", table_cell_style), Paragraph("Jyeshtha-Ashadha; Pre-monsoon Heat", table_cell_style), Paragraph("Lake & Hydrological Festivals", table_cell_style)],
        [Paragraph("Varsha (Monsoon)", table_cell_bold), Paragraph("Mid-Jul to Mid-Sep", table_cell_style), Paragraph("Shravana-Bhadrapada; Sowing Rains", table_cell_style), Paragraph("Nuakhai (Odisha first-grain harvest)", table_cell_style)],
        [Paragraph("Sharad (Autumn)", table_cell_bold), Paragraph("Mid-Sep to Mid-Nov", table_cell_style), Paragraph("Ashvina-Kartika; Post-monsoon retreat", table_cell_style), Paragraph("Onam (Kerala harvest & homecoming)", table_cell_style)],
        [Paragraph("Hemanta (Pre-Winter)", table_cell_bold), Paragraph("Mid-Nov to Mid-Jan", table_cell_style), Paragraph("Margashirsha-Pausha; Mountain frost", table_cell_style), Paragraph("Hornbill Festival (Nagaland gathering)", table_cell_style)],
        [Paragraph("Shishira (Winter)", table_cell_bold), Paragraph("Mid-Jan to Mid-Mar", table_cell_style), Paragraph("Magha-Phalguna; Winter Solstice", table_cell_style), Paragraph("Pongal, Magh Bihu, Lohri, Uttarayan, Losar", table_cell_style)],
    ]
    ritu_t = Table(ritu_rows, colWidths=[90, 100, 140, 150])
    ritu_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_indigo),
        ('BOX', (0,0), (-1,-1), 1, c_border),
        ('INNERGRID', (0,0), (-1,-1), 0.5, c_border),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(ritu_t)

    # Build the document with our dynamic running header/footer canvas
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Successfully generated PDF: {output_filename}")


if __name__ == '__main__':
    output_pdf = sys.argv[1] if len(sys.argv) > 1 else "docs/Utsav_Chronicle_SRS_Report.pdf"
    build_srs_pdf(output_pdf)
