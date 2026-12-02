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
    result = None
    if request.method == "POST":
        email = request.form["email"]
        SKU = request.form["SKU"]
        cantidad = request.form["cantidad"]
        result = f"El cliente con el email {email} pidio {cantidad} de {SKU}"
    return render_template("new_order.html", result=result)



#Executes the server only if it is being executed from this specific file.
if __name__ == "__main__":
    app.run(debug=True)
