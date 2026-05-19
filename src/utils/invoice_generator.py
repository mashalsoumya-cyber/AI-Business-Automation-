from fpdf import FPDF
from datetime import datetime
import os

def generate_invoice(customer_name, customer_email, item_name, quantity, price):
    os.makedirs("invoices", exist_ok=True)

    total = quantity * price
    date_text = datetime.now().strftime("%d-%m-%Y")
    file_name = f"invoice_{customer_name.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d%H%M%S')}.pdf"
    file_path = os.path.join("invoices", file_name)

    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial", "B", 18)
    pdf.cell(0, 12, "AI Business Automation Platform", ln=True, align="C")

    pdf.set_font("Arial", "B", 15)
    pdf.cell(0, 10, "INVOICE", ln=True, align="C")

    pdf.ln(10)

    pdf.set_font("Arial", "", 12)
    pdf.cell(0, 10, f"Date: {date_text}", ln=True)
    pdf.cell(0, 10, f"Customer Name: {customer_name}", ln=True)
    pdf.cell(0, 10, f"Customer Email: {customer_email}", ln=True)

    pdf.ln(10)

    pdf.set_font("Arial", "B", 12)
    pdf.cell(70, 10, "Item/Service", border=1)
    pdf.cell(35, 10, "Quantity", border=1)
    pdf.cell(40, 10, "Price", border=1)
    pdf.cell(40, 10, "Total", border=1)
    pdf.ln()

    pdf.set_font("Arial", "", 12)
    pdf.cell(70, 10, item_name, border=1)
    pdf.cell(35, 10, str(quantity), border=1)
    pdf.cell(40, 10, f"Rs. {price}", border=1)
    pdf.cell(40, 10, f"Rs. {total}", border=1)

    pdf.ln(20)

    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, f"Grand Total: Rs. {total}", ln=True)

    pdf.ln(15)

    pdf.set_font("Arial", "I", 11)
    pdf.cell(0, 10, "Thank you for your business!", ln=True, align="C")

    pdf.output(file_path)

    return file_path