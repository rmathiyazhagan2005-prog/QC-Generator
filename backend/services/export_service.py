"""
Export service for PDF and DOCX generation
"""
import io
from datetime import datetime
from typing import Dict, Any
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
import logging

logger = logging.getLogger(__name__)

class ExportService:
    """Service for exporting QC data to PDF and DOCX"""
    
    @staticmethod
    def generate_pdf(
        project_data: Dict[str, Any],
        output_filename: str = None
    ) -> io.BytesIO:
        """
        Generate PDF report
        
        Args:
            project_data: Project data with generated output
            output_filename: Optional filename
            
        Returns:
            BytesIO object containing PDF data
        """
        try:
            buffer = io.BytesIO()
            doc = SimpleDocTemplate(buffer, pagesize=letter)
            story = []
            styles = getSampleStyleSheet()
            
            # Custom styles
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=24,
                textColor=colors.HexColor('#1e40af'),
                spaceAfter=30,
                alignment=1  # Center
            )
            
            heading_style = ParagraphStyle(
                'CustomHeading',
                parent=styles['Heading2'],
                fontSize=14,
                textColor=colors.HexColor('#1e40af'),
                spaceAfter=12,
                spaceBefore=12
            )
            
            # Title
            title = Paragraph(
                f"QC Procedure Report: {project_data.get('product_name')}",
                title_style
            )
            story.append(title)
            story.append(Spacer(1, 0.3*inch))
            
            # Project Info
            project_info = [
                ["Field", "Value"],
                ["Product Name", project_data.get('product_name', 'N/A')],
                ["Category", project_data.get('category', 'N/A')],
                ["Risk Level", project_data.get('risk_level', 'N/A')],
                ["Generated Date", datetime.now().strftime("%Y-%m-%d %H:%M:%S")]
            ]
            
            project_table = Table(project_info)
            project_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e40af')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 11),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            story.append(project_table)
            story.append(PageBreak())
            
            # Generated output sections
            output = project_data.get('generated_output', {})
            
            # QC Procedures
            if output.get('quality_control_procedures'):
                story.append(Paragraph("Quality Control Procedures", heading_style))
                
                procedures_data = [["Step", "Description", "Tools Required"]]
                for proc in output['quality_control_procedures']:
                    procedures_data.append([
                        proc.get('step', ''),
                        proc.get('description', ''),
                        proc.get('tools_required', '')
                    ])
                
                proc_table = Table(procedures_data, colWidths=[1.5*inch, 2.5*inch, 1.5*inch])
                proc_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e40af')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 10),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                    ('GRID', (0, 0), (-1, -1), 1, colors.grey)
                ]))
                
                story.append(proc_table)
                story.append(PageBreak())
            
            # Inspection Checklists
            if output.get('inspection_checklists'):
                story.append(Paragraph("Inspection Checklists", heading_style))
                
                checklist_data = [["Item", "Criteria", "Method"]]
                for item in output['inspection_checklists']:
                    checklist_data.append([
                        item.get('item', ''),
                        item.get('criteria', ''),
                        item.get('method', '')
                    ])
                
                checklist_table = Table(checklist_data, colWidths=[1.5*inch, 2.5*inch, 1.5*inch])
                checklist_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e40af')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 10),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                    ('GRID', (0, 0), (-1, -1), 1, colors.grey)
                ]))
                
                story.append(checklist_table)
                story.append(PageBreak())
            
            # Compliance Requirements
            if output.get('compliance_requirements'):
                story.append(Paragraph("Compliance Requirements", heading_style))
                
                compliance_data = [["Standard", "Requirement", "Status"]]
                for req in output['compliance_requirements']:
                    compliance_data.append([
                        req.get('standard', ''),
                        req.get('requirement', ''),
                        req.get('status', '')
                    ])
                
                compliance_table = Table(compliance_data, colWidths=[1.5*inch, 3.*inch, 1.*inch])
                compliance_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e40af')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 10),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                    ('GRID', (0, 0), (-1, -1), 1, colors.grey)
                ]))
                
                story.append(compliance_table)
                story.append(PageBreak())
            
            # Risk Analysis
            if output.get('risk_analysis'):
                story.append(Paragraph("Risk Analysis", heading_style))
                
                risk_data = [["Risk", "Impact", "Mitigation"]]
                for risk in output['risk_analysis']:
                    risk_data.append([
                        risk.get('risk', ''),
                        risk.get('impact', ''),
                        risk.get('mitigation', '')
                    ])
                
                risk_table = Table(risk_data, colWidths=[1.5*inch, 2.*inch, 2.5*inch])
                risk_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e40af')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 10),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                    ('GRID', (0, 0), (-1, -1), 1, colors.grey)
                ]))
                
                story.append(risk_table)
            
            # Build PDF
            doc.build(story)
            buffer.seek(0)
            
            logger.info(f"✓ Generated PDF for {project_data.get('product_name')}")
            return buffer
            
        except Exception as e:
            logger.error(f"Error generating PDF: {e}")
            raise
    
    @staticmethod
    def generate_docx(
        project_data: Dict[str, Any],
        output_filename: str = None
    ) -> io.BytesIO:
        """
        Generate DOCX document
        
        Args:
            project_data: Project data with generated output
            output_filename: Optional filename
            
        Returns:
            BytesIO object containing DOCX data
        """
        try:
            doc = Document()
            
            # Set up styles
            style = doc.styles['Normal']
            style.font.name = 'Calibri'
            style.font.size = Pt(11)
            
            # Title
            title = doc.add_heading(
                f"QC Procedure Report: {project_data.get('product_name')}",
                level=1
            )
            title_format = title.paragraph_format
            title_format.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
            
            # Project Info
            doc.add_heading("Project Information", level=2)
            info_table = doc.add_table(rows=5, cols=2)
            info_table.style = 'Light Grid Accent 1'
            
            info_cells = [
                ["Product Name", project_data.get('product_name', 'N/A')],
                ["Category", project_data.get('category', 'N/A')],
                ["Risk Level", project_data.get('risk_level', 'N/A')],
                ["Manufacturing Process", project_data.get('manufacturing_process', 'N/A')],
                ["Generated Date", datetime.now().strftime("%Y-%m-%d %H:%M:%S")]
            ]
            
            for i, (key, value) in enumerate(info_cells):
                info_table.rows[i].cells[0].text = key
                info_table.rows[i].cells[1].text = value
                # Bold first column
                for paragraph in info_table.rows[i].cells[0].paragraphs:
                    for run in paragraph.runs:
                        run.font.bold = True
            
            doc.add_paragraph()
            
            # Generated output
            output = project_data.get('generated_output', {})
            
            # QC Procedures
            if output.get('quality_control_procedures'):
                doc.add_heading("Quality Control Procedures", level=2)
                
                proc_table = doc.add_table(rows=1, cols=3)
                proc_table.style = 'Light Grid Accent 1'
                
                header_cells = proc_table.rows[0].cells
                header_cells[0].text = "Step"
                header_cells[1].text = "Description"
                header_cells[2].text = "Tools Required"
                
                for proc in output['quality_control_procedures']:
                    row_cells = proc_table.add_row().cells
                    row_cells[0].text = str(proc.get('step', ''))
                    row_cells[1].text = str(proc.get('description', ''))
                    row_cells[2].text = str(proc.get('tools_required', ''))
                
                doc.add_paragraph()
            
            # Inspection Checklists
            if output.get('inspection_checklists'):
                doc.add_heading("Inspection Checklists", level=2)
                
                checklist_table = doc.add_table(rows=1, cols=3)
                checklist_table.style = 'Light Grid Accent 1'
                
                header_cells = checklist_table.rows[0].cells
                header_cells[0].text = "Item"
                header_cells[1].text = "Criteria"
                header_cells[2].text = "Method"
                
                for item in output['inspection_checklists']:
                    row_cells = checklist_table.add_row().cells
                    row_cells[0].text = str(item.get('item', ''))
                    row_cells[1].text = str(item.get('criteria', ''))
                    row_cells[2].text = str(item.get('method', ''))
                
                doc.add_paragraph()
            
            # Testing Protocols
            if output.get('testing_protocols'):
                doc.add_heading("Testing Protocols", level=2)
                
                test_table = doc.add_table(rows=1, cols=3)
                test_table.style = 'Light Grid Accent 1'
                
                header_cells = test_table.rows[0].cells
                header_cells[0].text = "Test Name"
                header_cells[1].text = "Procedure"
                header_cells[2].text = "Expected Result"
                
                for test in output['testing_protocols']:
                    row_cells = test_table.add_row().cells
                    row_cells[0].text = str(test.get('test_name', ''))
                    row_cells[1].text = str(test.get('procedure', ''))
                    row_cells[2].text = str(test.get('expected_result', ''))
                
                doc.add_paragraph()
            
            # Compliance Requirements
            if output.get('compliance_requirements'):
                doc.add_heading("Compliance Requirements", level=2)
                
                comp_table = doc.add_table(rows=1, cols=3)
                comp_table.style = 'Light Grid Accent 1'
                
                header_cells = comp_table.rows[0].cells
                header_cells[0].text = "Standard"
                header_cells[1].text = "Requirement"
                header_cells[2].text = "Status"
                
                for req in output['compliance_requirements']:
                    row_cells = comp_table.add_row().cells
                    row_cells[0].text = str(req.get('standard', ''))
                    row_cells[1].text = str(req.get('requirement', ''))
                    row_cells[2].text = str(req.get('status', ''))
                
                doc.add_paragraph()
            
            # Risk Analysis
            if output.get('risk_analysis'):
                doc.add_heading("Risk Analysis", level=2)
                
                risk_table = doc.add_table(rows=1, cols=3)
                risk_table.style = 'Light Grid Accent 1'
                
                header_cells = risk_table.rows[0].cells
                header_cells[0].text = "Risk"
                header_cells[1].text = "Impact"
                header_cells[2].text = "Mitigation"
                
                for risk in output['risk_analysis']:
                    row_cells = risk_table.add_row().cells
                    row_cells[0].text = str(risk.get('risk', ''))
                    row_cells[1].text = str(risk.get('impact', ''))
                    row_cells[2].text = str(risk.get('mitigation', ''))
            
            # Save to BytesIO
            buffer = io.BytesIO()
            doc.save(buffer)
            buffer.seek(0)
            
            logger.info(f"✓ Generated DOCX for {project_data.get('product_name')}")
            return buffer
            
        except Exception as e:
            logger.error(f"Error generating DOCX: {e}")
            raise
