"""
PDF Invoice Generator
=====================
A beginner-friendly Python script to generate professional PDF invoices.

Dependencies:
To run this script, you need to install the 'reportlab' library.
Run the following command in your terminal/command prompt:

    pip install reportlab

How to Run:
    python generate_invoice.py
"""

import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def generate_invoice_pdf(filename, company_details, customer_details, invoice_details, items):
    """
    Generates a professionally formatted PDF invoice.
    
    Parameters:
        filename (str): Name or path of the output PDF file.
        company_details (dict): Information about the seller company.
        customer_details (dict): Information about the buyer customer.
        invoice_details (dict): Metadata like invoice number, date, and due date.
        items (list): A list of dictionaries, where each dict has:
                      - "name" (str): Item description
                      - "quantity" (int): Quantity purchased
                      - "price" (float): Price per unit
    """
    try:
        # 1. Page Configuration & Layout
        # Create a document template with Letter size and 0.75-inch (54 points) margins
        doc = SimpleDocTemplate(
            filename,
            pagesize=letter,
            rightMargin=54,
            leftMargin=54,
            topMargin=54,
            bottomMargin=54
        )
        
        # A list to store components that make up the PDF layout (flowables)
        story = []
        
        # Retrieve the default styles collection
        styles = getSampleStyleSheet()
        
        # 2. Typography Styles
        # Custom styles are defined to maintain consistency and design control
        company_name_style = ParagraphStyle(
            'CompanyName',
            parent=styles['Normal'],
            fontName='Helvetica-Bold',
            fontSize=22,
            leading=26,
            textColor=colors.HexColor("#1A365D")  # Elegant Navy/Dark Blue
        )
        
        company_address_style = ParagraphStyle(
            'CompanyAddress',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=9,
            leading=13,
            textColor=colors.HexColor("#4A5568")  # Slate Gray
        )
        
        invoice_title_style = ParagraphStyle(
            'InvoiceTitle',
            parent=styles['Normal'],
            fontName='Helvetica-Bold',
            fontSize=28,
            leading=32,
            alignment=2,  # Right-aligned
            textColor=colors.HexColor("#1A365D")
        )
        
        section_heading_style = ParagraphStyle(
            'SectionHeading',
            parent=styles['Normal'],
            fontName='Helvetica-Bold',
            fontSize=11,
            leading=15,
            textColor=colors.HexColor("#2D3748"),
            spaceAfter=4
        )
        
        body_style = ParagraphStyle(
            'InvoiceBody',
            parent=styles['Normal'],
            fontName='Helvetica',
            fontSize=9,
            leading=13,
            textColor=colors.HexColor("#2D3748")
        )
        
        thank_you_style = ParagraphStyle(
            'ThankYou',
            parent=styles['Normal'],
            fontName='Helvetica-Oblique',
            fontSize=11,
            leading=15,
            alignment=1,  # Center-aligned
            textColor=colors.HexColor("#718096")
        )

        # 3. Header Section (Company Info on left, "INVOICE" text on right)
        # Using a borderless table layout is a simple, robust way to align side-by-side content
        header_data = [
            [
                Paragraph(company_details.get("name", "Company Name"), company_name_style),
                Paragraph("INVOICE", invoice_title_style)
            ],
            [
                Paragraph(
                    f"{company_details.get('address', '')}<br/>"
                    f"Email: {company_details.get('email', '')}<br/>"
                    f"Phone: {company_details.get('phone', '')}",
                    company_address_style
                ),
                ""  # Empty spacer cell under the invoice title
            ]
        ]
        
        # Column widths: 300 points (left) and 204 points (right) = 504 points total printable width
        header_table = Table(header_data, colWidths=[300, 204])
        header_table.setStyle(TableStyle([
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('LEFTPADDING', (0, 0), (-1, -1), 0),
            ('RIGHTPADDING', (0, 0), (-1, -1), 0),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 0),
            ('TOPPADDING', (0, 0), (-1, -1), 0),
        ]))
        story.append(header_table)
        story.append(Spacer(1, 30))  # Horizontal space before details

        # 4. Metadata Section ("BILL TO" customer info, and Invoice details)
        bill_to_text = (
            f"<b>{customer_details.get('name', 'Customer')}</b><br/>"
            f"{customer_details.get('address', '')}<br/>"
            f"Email: {customer_details.get('email', '')}"
        )
        
        invoice_info_text = (
            f"<b>Invoice #:</b> {invoice_details.get('invoice_number', 'N/A')}<br/>"
            f"<b>Date:</b> {invoice_details.get('date', 'N/A')}<br/>"
            f"<b>Due Date:</b> {invoice_details.get('due_date', 'N/A')}"
        )
        
        metadata_data = [
            [
                Paragraph("BILL TO", section_heading_style),
                Paragraph("INVOICE DETAILS", section_heading_style)
            ],
            [
                Paragraph(bill_to_text, body_style),
                Paragraph(invoice_info_text, body_style)
            ]
        ]
        
        metadata_table = Table(metadata_data, colWidths=[300, 204])
        metadata_table.setStyle(TableStyle([
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('LEFTPADDING', (0, 0), (-1, -1), 0),
            ('RIGHTPADDING', (0, 0), (-1, -1), 0),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
            ('TOPPADDING', (0, 0), (-1, -1), 2),
        ]))
        story.append(metadata_table)
        story.append(Spacer(1, 30))

        # 5. Itemized Table Section
        # Header row
        table_data = [
            ["Item Description", "Quantity", "Price", "Total"]
        ]
        
        grand_total = 0.0
        
        # Calculate sub-totals and grand total, adding formatted strings to table rows
        for item in items:
            name = item.get("name", "Unnamed Item")
            qty = item.get("quantity", 0)
            price = item.get("price", 0.0)
            item_total = qty * price
            grand_total += item_total
            
            # Format numbers as local currency strings
            price_str = f"${price:,.2f}"
            total_str = f"${item_total:,.2f}"
            
            # Wrap item name in Paragraph to enable text auto-wrapping inside its cell
            item_desc = Paragraph(name, body_style)
            
            table_data.append([
                item_desc,
                str(qty),
                price_str,
                total_str
            ])
            
        # Append the grand total row
        table_data.append([
            "", 
            "", 
            "Grand Total:", 
            f"${grand_total:,.2f}"
        ])
        
        # Column widths partition the 504 points printable width cleanly
        # Item Description: 254 points, Qty: 70 points, Price: 90 points, Total: 90 points
        items_table = Table(table_data, colWidths=[254, 70, 90, 90])
        
        # Apply clean, modern table styling
        items_table.setStyle(TableStyle([
            # Table Header style
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#1A365D")),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 9),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
            ('TOPPADDING', (0, 0), (-1, 0), 8),
            
            # Alignments: Description is Left aligned, numerical columns are Right aligned
            ('ALIGN', (0, 0), (0, -1), 'LEFT'),
            ('ALIGN', (1, 0), (-1, -1), 'RIGHT'),
            
            # Table Body rows
            ('BACKGROUND', (0, 1), (-1, -2), colors.HexColor("#F7FAFC")),
            ('TEXTCOLOR', (0, 1), (-1, -2), colors.HexColor("#2D3748")),
            ('FONTNAME', (0, 1), (-1, -2), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -2), 9),
            ('BOTTOMPADDING', (0, 1), (-1, -2), 6),
            ('TOPPADDING', (0, 1), (-1, -2), 6),
            
            # Light borders between items
            ('GRID', (0, 0), (-1, -2), 0.5, colors.HexColor("#E2E8F0")),
            
            # Grand Total row styling
            ('FONTNAME', (2, -1), (-1, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (2, -1), (-1, -1), 10),
            ('TEXTCOLOR', (2, -1), (-1, -1), colors.HexColor("#1A365D")),
            ('LINEABOVE', (2, -1), (-1, -1), 1.5, colors.HexColor("#1A365D")),  # Border line above total
            ('BOTTOMPADDING', (0, -1), (-1, -1), 8),
            ('TOPPADDING', (0, -1), (-1, -1), 8),
        ]))
        
        story.append(items_table)
        story.append(Spacer(1, 50))

        # 6. Thank You Footer
        story.append(Paragraph("Thank you for your business!", thank_you_style))
        
        # Build the PDF using document elements list
        doc.build(story)
        print(f"Success: Invoice generated successfully and saved as '{filename}'.")
        
    except PermissionError:
        print(f"Error: Permission denied. Make sure the file '{filename}' is not open in another program.")
    except Exception as e:
        print(f"Error: An unexpected error occurred while generating the PDF: {e}")

# If the script is run directly, execute the generator with sample data
if __name__ == "__main__":
    # Define Sample Data for the Invoice
    sample_company = {
        "name": "Starlight Web Solutions LLC",
        "address": "123 Innovation Way, Suite 400, San Francisco, CA 94107",
        "email": "billing@starlightweb.com",
        "phone": "+1 (555) 019-2834"
    }
    
    sample_customer = {
        "name": "Acme Corporation",
        "address": "987 Enterprise Blvd, Building B, Austin, TX 78701",
        "email": "ap@acme.com"
    }
    
    sample_invoice_details = {
        "invoice_number": "INV-2026-0042",
        "date": "May 23, 2026",
        "due_date": "June 22, 2026"
    }
    
    sample_items = [
        {
            "name": "Custom Software Development (Web & API Integration)",
            "quantity": 1,
            "price": 3200.00
        },
        {
            "name": "Cloud Deployment & AWS Infrastructure Setup",
            "quantity": 1,
            "price": 1250.00
        },
        {
            "name": "Ongoing Monthly Support & SLA Maintenance",
            "quantity": 3,
            "price": 250.00
        }
    ]
    
    output_filename = "invoice.pdf"
    
    # Run the generator function
    generate_invoice_pdf(
        filename=output_filename,
        company_details=sample_company,
        customer_details=sample_customer,
        invoice_details=sample_invoice_details,
        items=sample_items
    )
