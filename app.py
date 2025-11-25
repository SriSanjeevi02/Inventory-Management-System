from flask import Flask, render_template, request, redirect, url_for, flash, send_file
import json
import os
import csv

app = Flask(__name__)
app.secret_key = 'dev-secret-change-me'

DATA_PATH = os.path.join(os.path.dirname(__file__), 'data')
STOCK_FILE = os.path.join(DATA_PATH, 'stock.json')

DEFAULT_STOCK = [
    {"name": "Blue Ballpoint Pen", "quantity": 120, "image": "images/fine-grip-blue-ball-pen-for-smooth-hand-writing-use-in-school-and-office-885.jpg"},
    {"name": "A4 Notebook", "quantity": 75, "image": "images/51qbF79ow0L._AC_UF1000,1000_QL80_.jpg"},
    {"name": "Stapler", "quantity": 30, "image": "images/MINI-10.webp"},
    {"name": "Highlighter Set", "quantity": 40, "image": "images/61DNYutKanL.jpg"},
    {"name": "Sticky Notes", "quantity": 200, "image": "images/61wIsNvhGgL.jpg"}
]

os.makedirs(DATA_PATH, exist_ok=True)


def load_stock():
    if not os.path.exists(STOCK_FILE):
        save_stock(DEFAULT_STOCK)
        return DEFAULT_STOCK.copy()
    with open(STOCK_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_stock(stock):
    with open(STOCK_FILE, 'w', encoding='utf-8') as f:
        json.dump(stock, f, indent=2, ensure_ascii=False)


# Add a simple in-memory recent activity log
RECENT_ACTIVITY = []

def log_activity(action, product, qty):
    RECENT_ACTIVITY.insert(0, {'action': action, 'product': product, 'qty': qty})
    if len(RECENT_ACTIVITY) > 5:
        RECENT_ACTIVITY.pop()


@app.route('/')
def index():
    stock = load_stock()
    carousel = [p['image'] for p in stock[:3]]
    product_names = [p['name'] for p in stock]
    product_quantities = [p['quantity'] for p in stock]
    low_stock = [p for p in stock if p['quantity'] < 20]
    total_products = len(stock)
    recent_sales = []  # Placeholder, implement if you track sales
    return render_template(
        'index.html',
        carousel=carousel,
        product_names=product_names,
        product_quantities=product_quantities,
        low_stock=low_stock,
        recent_sales=recent_sales,
        total_products=total_products,
        recent_activity=RECENT_ACTIVITY
    )


@app.route('/add-stock', methods=['GET', 'POST'])
def add_stock():
    stock = load_stock()
    if request.method == 'POST':
        product = request.form.get('product')
        qty = request.form.get('quantity')
        try:
            qty = int(qty)
        except (ValueError, TypeError):
            flash('Please enter a valid quantity.', 'error')
            return redirect(url_for('add_stock'))
        for p in stock:
            if p['name'] == product:
                p['quantity'] += qty
                save_stock(stock)
                log_activity('Added', product, qty)
                flash(f'Added {qty} to {product}. New quantity: {p["quantity"]}', 'success')
                return redirect(url_for('add_stock'))
        flash('Product not found.', 'error')
        return redirect(url_for('add_stock'))
    return render_template('add_stock.html', stock=stock)


@app.route('/record-sale', methods=['GET', 'POST'])
def record_sale():
    stock = load_stock()
    if request.method == 'POST':
        product = request.form.get('product')
        qty = request.form.get('quantity')
        try:
            qty = int(qty)
        except (ValueError, TypeError):
            flash('Please enter a valid quantity.', 'error')
            return redirect(url_for('record_sale'))
        for p in stock:
            if p['name'] == product:
                if p['quantity'] < qty:
                    flash(f'Not enough stock. Only {p["quantity"]} units available.', 'error')
                else:
                    p['quantity'] -= qty
                    save_stock(stock)
                    log_activity('Sold', product, qty)
                    flash(f'Sale recorded. {p["name"]} now has {p["quantity"]} units left.', 'success')
                return redirect(url_for('record_sale'))
        flash('Product not found.', 'error')
        return redirect(url_for('record_sale'))
    return render_template('record_sale.html', stock=stock)


@app.route('/view-stock')
def view_stock():
    stock = load_stock()
    return render_template('view_stock.html', stock=stock)


@app.route('/generate-report')
def generate_report():
    stock = load_stock()
    total = sum(p['quantity'] for p in stock)
    low = [p['name'] for p in stock if p['quantity'] < 20]
    return render_template('generate_report.html', stock=stock, total=total, low=low)


@app.route('/export-csv')
def export_csv():
    stock = load_stock()
    csv_path = os.path.join(DATA_PATH, 'stock_export.csv')
    with open(csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Product', 'Quantity'])
        for p in stock:
            writer.writerow([p['name'], p['quantity']])
    return send_file(csv_path, as_attachment=True)


@app.route('/reset-data', methods=['POST'])
def reset_data():
    save_stock(DEFAULT_STOCK)
    flash('Stock data has been reset to defaults.', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
