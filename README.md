# Stationery Inventory Management System (Flask)

A modern, full-featured inventory management web app for stationery shops, built with Python and Flask.

## Features
- Home page with animated carousel and dashboard
- Add Stock: update quantities for existing products
- Record Sale: decrease stock for products
- View Stock: see all products with images and live quantities
- Generate Report: table, total, and low stock alerts
- Modern, responsive UI (no JavaScript required)
- Data stored in `data/stock.json`

## Setup & Run
1. **Install dependencies** (in your project folder):
   ```powershell
   pip install -r requirements.txt
   ```
2. **Run the Flask app:**
   ```powershell
   python app.py
   ```
3. **Open in browser:**
   Go to [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Customization
- Add your own product images to `static/images/` and update `data/stock.json`.
- Edit styles in `static/css/style.css` for a unique look.

## Notes
- All logic is handled server-side with Python/Flask.
- No JavaScript is required for core features.
- For deployment, see Flask documentation for production options.
