from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
import markdown
import re

def generate_pdf_invoice(invoice_data, output_path='invoice.pdf'):
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=72
    )

    # Container for the 'Flowable' objects
    elements = []
    
    # Styles
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name='CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=30,
        alignment=1  # Center alignment
    ))
    
    # Add Title
    elements.append(Paragraph("INVOICE", styles['CustomTitle']))
    
    # Add Invoice Details
    elements.append(Paragraph(f"Invoice Number: {invoice_data['invoice_number']}", styles['Normal']))
    elements.append(Paragraph(f"Date: {invoice_data['date']}", styles['Normal']))
    elements.append(Spacer(1, 12))
    
    # Add Customer Details
    elements.append(Paragraph("Bill To:", styles['Heading3']))
    elements.append(Paragraph(f"Name: {invoice_data['customer']['name']}", styles['Normal']))
    elements.append(Paragraph(f"Address: {invoice_data['customer']['billing_address']}", styles['Normal']))
    elements.append(Spacer(1, 12))
    
    # Process AI-generated details
    if 'ai_generated_details' in invoice_data:
        # Remove markdown formatting
        ai_content = invoice_data['ai_generated_details']
        
        # Convert markdown tables to data for reportlab table
        table_data = []
        if '**Description** | **Quantity** | **Unit Price (₹)** | **Amount (₹)**' in ai_content:
            # Extract table data
            table_pattern = r'\*\*Description\*\* \| \*\*Quantity\*\* \| \*\*Unit Price \(₹\)\*\* \| \*\*Amount \(₹\)\*\*\n(.*?)\n\*\*Subtotal:'
            table_match = re.search(table_pattern, ai_content, re.DOTALL)
            
            if table_match:
                table_content = table_match.group(1)
                rows = table_content.strip().split('\n')
                header = ['Description', 'Quantity', 'Unit Price (₹)', 'Amount (₹)']
                table_data.append(header)
                
                for row in rows:
                    if '---|---|---|---' not in row:  # Skip markdown table formatting
                        cells = [cell.strip() for cell in row.split('|')]
                        if len(cells) == 4:
                            table_data.append(cells)
                
                # Create table
                if len(table_data) > 1:
                    table = Table(table_data, colWidths=[4*inch, 1*inch, 1.25*inch, 1.25*inch])
                    table.setStyle(TableStyle([
                        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                        ('FONTSIZE', (0, 0), (-1, 0), 14),
                        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                        ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                        ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
                        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                        ('FONTSIZE', (0, 1), (-1, -1), 12),
                        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                        ('GRID', (0, 0), (-1, -1), 1, colors.black)
                    ]))
                    elements.append(table)
    
    # Add Total Amount
    elements.append(Spacer(1, 20))
    elements.append(Paragraph(f"Total Amount: {invoice_data['currency']}{invoice_data['total']}", styles['Heading3']))
    
    # Add Payment Terms and Notes (if available in AI content)
    if 'ai_generated_details' in invoice_data:
        payment_terms = re.search(r'\*\*Payment Terms:\*\*(.*?)\*\*Notes:', ai_content, re.DOTALL)
        if payment_terms:
            elements.append(Spacer(1, 20))
            elements.append(Paragraph("Payment Terms:", styles['Heading3']))
            terms_text = payment_terms.group(1).strip().replace('*', '').replace('\n\n', '\n')
            elements.append(Paragraph(terms_text, styles['Normal']))

    # Build the PDF
    doc.build(elements)

# Example usage in your Flask route
def create_invoice_pdf(invoice_data):
    output_path = f"invoice_{invoice_data['invoice_number']}.pdf"
    generate_pdf_invoice(invoice_data, output_path)
    return output_path
