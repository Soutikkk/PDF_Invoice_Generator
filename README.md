# PDF Invoice Generator 📄✨

A beginner-friendly, clean, and professional Python script to automatically generate beautifully styled PDF invoices. It uses the `reportlab` library and features a clean layout, consistent color scheme, and structured invoice information.

---

## 🚀 Features

- **Professional Layout**: Designed using modern typography hierarchy and grid lines.
- **Auto-wrapping Columns**: Wrap item names automatically within cells so they never clip or spill over.
- **Accurate Sub-totals**: Dynamically calculates per-item totals and the grand total.
- **Clean Color Scheme**: Uses elegant deep navy (`#1A365D`) for table headers, and slate gray accents.
- **Beginner-Friendly**: Heavily commented code, no complex OOP patterns, making it easy to learn and modify.
- **Safety First**: Includes basic error and permission handling.

---

## 📁 Project Structure

```text
PDF Invoice Generator/
├── generate_invoice.py    # Main Python script (logic, styling & sample data)
├── README.md              # Project documentation
└── invoice.pdf            # The generated PDF invoice
```

---

## 🛠️ Setup & Installation

### 1. Prerequisites
Ensure you have **Python 3.x** installed on your system. You can verify this by running:
```bash
python --version
```

### 2. Install Dependencies
This project uses the `reportlab` library for PDF creation. Install it using `pip`:
```bash
pip install reportlab
```

---

## ⚙️ How to Run

1. Clone or download this repository to your local machine.
2. Open your terminal or command prompt in the project directory.
3. Run the generator script:
   ```bash
   python generate_invoice.py
   ```
4. Upon successful execution, a success message will display:
   ```text
   Success: Invoice generated successfully and saved as 'invoice.pdf'.
   ```
5. Open `invoice.pdf` in any PDF viewer to see your professional invoice!

---

## ✍️ Customizing the Invoice

You can easily customize the invoice content by modifying the dictionary parameters inside the `if __name__ == "__main__":` block at the bottom of the `generate_invoice.py` file:

```python
# Sample data definition
sample_company = {
    "name": "Your Company Name",
    "address": "Your Company Address",
    "email": "contact@yourcompany.com",
    "phone": "+1 (555) 012-3456"
}

sample_customer = {
    "name": "Customer Name",
    "address": "Customer Billing Address",
    "email": "customer@email.com"
}

sample_invoice_details = {
    "invoice_number": "INV-2026-0001",
    "date": "May 23, 2026",
    "due_date": "June 22, 2026"
}

sample_items = [
    {
        "name": "Product or Service Description",
        "quantity": 2,
        "price": 150.00
    }
]
```

---

## 📜 License

This project is open-source and available under the [MIT License](LICENSE). Feel free to use, modify, and distribute it for personal or commercial projects.
