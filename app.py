from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# Connect to the SQLite database
def get_db_connection():
    conn = sqlite3.connect('customer_interaction.db')
    conn.row_factory = sqlite3.Row  # To fetch results as dictionaries
    return conn

# Create tables and sample data (for first-time setup)
def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    # Customer Table
    cursor.execute('''CREATE TABLE IF NOT EXISTS Customer (
                        customer_id INTEGER PRIMARY KEY,
                        first_name TEXT,
                        last_name TEXT,
                        email TEXT,
                        phone_number TEXT,
                        address TEXT,
                        registration_date TEXT
                      )''')

    # Interaction Table
    cursor.execute('''CREATE TABLE IF NOT EXISTS Interaction (
                        interaction_id INTEGER PRIMARY KEY,
                        customer_id INTEGER,
                        interaction_type TEXT,
                        interaction_date TEXT,
                        notes TEXT,
                        FOREIGN KEY (customer_id) REFERENCES Customer(customer_id)
                      )''')

    # Product Table
    cursor.execute('''CREATE TABLE IF NOT EXISTS Product (
                        product_id INTEGER PRIMARY KEY,
                        name TEXT,
                        description TEXT,
                        price REAL,
                        stock_quantity INTEGER
                      )''')

    # Order Table
    cursor.execute('''CREATE TABLE IF NOT EXISTS "Order" (
                        order_id INTEGER PRIMARY KEY,
                        customer_id INTEGER,
                        order_date TEXT,
                        total_amount REAL,
                        status TEXT,
                        FOREIGN KEY (customer_id) REFERENCES Customer(customer_id)
                      )''')

    # Order_Item Table
    cursor.execute('''CREATE TABLE IF NOT EXISTS Order_Item (
                        order_item_id INTEGER PRIMARY KEY,
                        order_id INTEGER,
                        product_id INTEGER,
                        quantity INTEGER,
                        price REAL,
                        FOREIGN KEY (order_id) REFERENCES "Order"(order_id),
                        FOREIGN KEY (product_id) REFERENCES Product(product_id)
                      )''')

    # Employee Table
    cursor.execute('''CREATE TABLE IF NOT EXISTS Employee (
                        employee_id INTEGER PRIMARY KEY,
                        first_name TEXT,
                        last_name TEXT,
                        role TEXT,
                        email TEXT,
                        phone_number TEXT,
                        salary REAL,
                        hire_date TEXT
                      )''')

    # Insert Sample Customer
    cursor.execute('''INSERT INTO Customer (first_name, last_name, email, phone_number, address, registration_date)
                      VALUES (?, ?, ?, ?, ?, ?)''', 
                   ('John', 'Doe', 'john.doe@example.com', '1234567890', '123 Main St, City, Country', '2025-04-22'))

    # Commit and close connection
    conn.commit()
    conn.close()

# Initialize DB on first run
init_db()

# Home route (renders the front page)
@app.route('/')
def index():
    return render_template('index.html')

# Customer Management Routes
@app.route('/customers', methods=['GET'])
def get_customers():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Customer")
    customers = cursor.fetchall()
    conn.close()
    return jsonify([dict(customer) for customer in customers])

@app.route('/customers', methods=['POST'])
def add_customer():
    new_customer = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''INSERT INTO Customer (first_name, last_name, email, phone_number, address, registration_date)
                      VALUES (?, ?, ?, ?, ?, ?)''', 
                   (new_customer['first_name'], new_customer['last_name'], new_customer['email'],
                    new_customer['phone_number'], new_customer['address'], new_customer['registration_date']))
    conn.commit()
    conn.close()
    return jsonify({"message": "Customer added successfully"}), 201

# Interaction Tracking Routes
@app.route('/interactions', methods=['GET'])
def get_interactions():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Interaction")
    interactions = cursor.fetchall()
    conn.close()
    return jsonify([dict(interaction) for interaction in interactions])

@app.route('/interactions', methods=['POST'])
def add_interaction():
    new_interaction = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''INSERT INTO Interaction (customer_id, interaction_type, interaction_date, notes)
                      VALUES (?, ?, ?, ?)''',
                   (new_interaction['customer_id'], new_interaction['interaction_type'],
                    new_interaction['interaction_date'], new_interaction['notes']))
    conn.commit()
    conn.close()
    return jsonify({"message": "Interaction added successfully"}), 201

# Sales and Order Routes
@app.route('/orders', methods=['GET'])
def get_orders():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM 'Order'")
    orders = cursor.fetchall()
    conn.close()
    return jsonify([dict(order) for order in orders])

@app.route('/orders', methods=['POST'])
def add_order():
    new_order = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''INSERT INTO 'Order' (customer_id, order_date, total_amount, status)
                      VALUES (?, ?, ?, ?)''',
                   (new_order['customer_id'], new_order['order_date'], new_order['total_amount'], new_order['status']))
    conn.commit()
    conn.close()
    return jsonify({"message": "Order added successfully"}), 201

# Product Catalog Routes
@app.route('/products', methods=['GET'])
def get_products():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Product")
    products = cursor.fetchall()
    conn.close()
    return jsonify([dict(product) for product in products])

@app.route('/products', methods=['POST'])
def add_product():
    new_product = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''INSERT INTO Product (name, description, price, stock_quantity)
                      VALUES (?, ?, ?, ?)''',
                   (new_product['name'], new_product['description'], new_product['price'], new_product['stock_quantity']))
    conn.commit()
    conn.close()
    return jsonify({"message": "Product added successfully"}), 201

# Employee Management Routes
@app.route('/employees', methods=['GET'])
def get_employees():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Employee")
    employees = cursor.fetchall()
    conn.close()
    return jsonify([dict(employee) for employee in employees])

@app.route('/employees', methods=['POST'])
def add_employee():
    new_employee = request.get_json()
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''INSERT INTO Employee (first_name, last_name, role, email, phone_number, salary, hire_date)
                      VALUES (?, ?, ?, ?, ?, ?, ?)''',
                   (new_employee['first_name'], new_employee['last_name'], new_employee['role'],
                    new_employee['email'], new_employee['phone_number'], new_employee['salary'],
                    new_employee['hire_date']))
    conn.commit()
    conn.close()
    return jsonify({"message": "Employee added successfully"}), 201

# Run the Flask app
if __name__ == "__main__":
    app.run(debug=True)

