from flask import Flask, render_template, request
import sqlite3
from pathlib import Path
from datetime import datetime
import os

app = Flask(__name__)

root = Path(__file__).parent.parent
db_path = root / "database" / "orders.db"

def connect():
    connection = sqlite3.connect(db_path)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

@app.route("/inventory")
def read_products():
    connection = connect()
    try:
        products = connection.execute("SELECT SKU, product_name, stock FROM products").fetchall()
        return render_template("inventory.html", products=products)
    finally:
        connection.close()

@app.route("/orders/new", methods=["GET","POST"])
def new_order():
    errors = []
    result = None
    current_date = datetime.now().isoformat()
    if request.method == "POST":
        email = request.form["email"]
        SKU = request.form["SKU"]
        quantity = request.form["quantity"]

        try:
            quantity = int(quantity)
        except ValueError: 
            quantity = None

        connection = connect()
        
        try:
            client = connection.execute(
                "SELECT * FROM clients WHERE email = ?",
                (email,)
            ).fetchone()

            product = connection.execute(
                "SELECT * FROM products WHERE SKU = ?",
                (SKU,)
            ).fetchone()
        finally:
            connection.close() 

        if client is None:
            errors.append("El cliente no existe")
        if product is None:
            errors.append("El producto no existe")
        if quantity is None or quantity <= 0:
            errors.append("La cantidad debe ser un numero positivo") 
        if product is not None and quantity is not None and quantity > 0 :
            if quantity > product[5]:
                errors.append(f"Actualmente no contamos con tanto stock del producto, tenemos solamente {product[5]}")
        if client is not None and quantity is not None and product is not None:
            total = quantity * product[7] # total amount of the order
            new_debt = total + client[3] #The debt the client would have if the order is accepted
            if new_debt > client[2]: #if the current debt is superior than the credit limit the order is rejected.
                errors.append("El pedido excede el credito del cliente")

        if not errors:
            #In this block we update and insert all the data from the form.
            connection = connect()
            try:
                stock_discount = connection.execute(
                    "UPDATE products SET stock = stock - ? WHERE id = ? AND stock >= ?",
                    (quantity, product[0], quantity)
                )

                update_debt = connection.execute(
                    "UPDATE clients SET debt = debt + ? WHERE id = ? AND debt + ? <= credit_limit",
                    (total, client[0], total)
                )

                if stock_discount.rowcount == 0:
                    connection.rollback()
                    errors.append(f"Actualmente no contamos con tanto stock del producto, tenemos solamente {product[5]}")
                elif update_debt.rowcount == 0:
                    connection.rollback()
                    errors.append("El pedido excede el credito del cliente")
                else:
                    order = connection.execute(
                        "INSERT INTO orders (client_id, order_date) VALUES (?, ?)",
                        (client[0], current_date)
                    )
                    order_id = order.lastrowid #lastrowid storages the last it registered

                    connection.execute(
                        "INSERT INTO order_items (product_id, order_id, amount, unit_price) VALUES (?, ?, ?, ?)",
                        (product[0], order_id, quantity, product[7])
                    )
                
                    connection.commit()
                    result = f"Orden #{order_id} creada"
            finally:
                connection.close()

    return render_template("new_order.html", result=result, errors=errors)


#Executes the server only if it is being executed from this specific file.
if __name__ == "__main__":
    debug_mode = os.environ.get("ERP_DEBUG", "0") == "1"
    app.run(debug=debug_mode)
