from io import BytesIO
from flask import send_file
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def generate_pdf_report(user, report_type, report_id, title, details_data):
    """Generates a high-quality PDF report for KrishiMitra analyses."""
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer, pagesize=letter,
        rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40
    )
    
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=22,
        textColor=colors.HexColor('#1B5E20'), # KrishiMitra Primary Green
        alignment=1,
        spaceAfter=15
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        textColor=colors.HexColor('#555555'),
        alignment=1,
        spaceAfter=30
    )
    
    normal_style = ParagraphStyle(
        'NormalPara',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#222222')
    )
    
    bold_style = ParagraphStyle(
        'BoldPara',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        textColor=colors.HexColor('#1B5E20')
    )
    
    story = []
    
    # Title & Subtitle
    story.append(Paragraph("KrishiMitra Agricultural Intelligence", title_style))
    story.append(Paragraph(f"Official Agricultural Health Summary Report — {title}", subtitle_style))
    story.append(Spacer(1, 10))
    
    # Metadata table (Farmer profile information)
    meta_table_data = [
        [Paragraph("<b>Farmer Name:</b>", bold_style), Paragraph(user.name, normal_style),
         Paragraph("<b>Farm Size:</b>", bold_style), Paragraph(f"{user.farm.size_acres} Acres", normal_style)],
        [Paragraph("<b>Location:</b>", bold_style), Paragraph(user.farm.location or 'Not Specified', normal_style),
         Paragraph("<b>Soil Type:</b>", bold_style), Paragraph(user.farm.soil_type, normal_style)]
    ]
    meta_table = Table(meta_table_data, colWidths=[110, 150, 100, 150])
    meta_table.setStyle(TableStyle([
        ('LINEBELOW', (0,0), (-1,-1), 0.5, colors.HexColor('#E8F5E9')),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 25))
    
    # Main details table
    main_rows = []
    for item in details_data:
        label = Paragraph(f"<b>{item[0]}</b>", bold_style)
        value = Paragraph(item[1].replace('\n', '<br/>'), normal_style)
        main_rows.append([label, value])
        
    main_table = Table(main_rows, colWidths=[180, 350])
    main_table.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#A5D6A7')),
        ('BACKGROUND', (0,0), (0,-1), colors.HexColor('#F8F9FA')),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 10),
        ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(main_table)
    story.append(Spacer(1, 40))
    
    # Disclaimer / Footer
    footer_style = ParagraphStyle(
        'FooterStyle',
        parent=styles['Italic'],
        fontSize=8,
        textColor=colors.HexColor('#777777'),
        alignment=1
    )
    story.append(Paragraph("This report is generated dynamically by KrishiMitra AI Smart Farming System. Recommendations should be validated with local experts if anomalies persist.", footer_style))
    
    # Build Document
    doc.build(story)
    buffer.seek(0)
    
    filename_pdf = f"krishimitra_{report_type}_{report_id}.pdf"
    return send_file(buffer, as_attachment=True, download_name=filename_pdf, mimetype='application/pdf')
