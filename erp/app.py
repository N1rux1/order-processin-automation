from flask import Flask, render_template, request
import sqlite3
from pathlib import Path

app = Flask(__name__)

root = Path(__file__).parent.parent
db_path = root / "database" / "orders.db"

@app.route("/inventory")
def read_products():
    connection = sqlite3.connect(db_path)
    products = connection.execute("SELECT SKU, product_name, stock FROM products").fetchall()
    connection.close()
    return render_template("inventory.html", products=products)

@app.route("/orders/new", methods=["GET","POST"])
def new_order():
    errors = []
    result = None
    if request.method == "POST":
        email = request.form["email"]
        SKU = request.form["SKU"]
        quantity = request.form["quantity"]

        try:
            quantity = int(quantity)
        except ValueError: 
            quantity = None

        connection = sqlite3.connect(db_path)

        client = connection.execute(
            "SELECT * FROM clients WHERE email = ?",
            (email,)
        ).fetchone()

        product = connection.execute(
            "SELECT * FROM products WHERE SKU = ?",
            (SKU,)
        ).fetchone()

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

        if not errors:
            result = f"{client}{quantity}{product}"

    return render_template("new_order.html", result=result, errors=errors)



#Executes the server only if it is being executed from this specific file.
if __name__ == "__main__":
    app.run(debug=True)
