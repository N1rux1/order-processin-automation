import sqlite3
from pathlib import Path
import sys

products = [
    ("SKU-00418", "saco", "Alimento para gallina", "El Granero", 158, 40, 28.50),
    ("SKU-00419", "saco", "Alimento para cabra", "El Granero", 58, 40, 38.50),
    ("SKU-00420", "bulto", "Heno", "El Granero", 30, 25, 40),
    ("SKU-00421", "libra", "Semillas de manzano", "El Granero", 0, 0.45, 41.05),
    ("SKU-00422", "quintal", "granos de maiz", "El Granero", 97, 46, 21.95)
]

clients = [
    ("Criadero San Francisco", 10000, 500, "compras@criaderosanfrancisco.example"),
    ("Granja Los Pinos", 5000, 4800, "pedidos@granjalospinos.example"),
    ("Avícola El Sol", 3000, 3500, "admin@avicolaelsol.example")
]

aliases = [
    (1, "alimento gallina"),
    (1, "concentrado ponedoras"),
    (1, "alimento para pollos"),
    (2, "alimento cabra"),
    (2, "concentrado caprino"),
    (3, "heno"),
    (3, "pacas de heno"),
    (4, "semillas manzano"),
    (4, "semilla de manzana"),
    (5, "maiz"),
    (5, "maiz amarillo"),
    (5, "granos de maiz"),
]

folder = Path(__file__).parent #Obtains the correct path
db_path = folder / "orders.db" #Unites the path + file's name to create the db
schema_path = folder / "schema.sql"

db_instructions = schema_path.read_text(encoding="utf-8") #Reads the text form schema.sql

if db_path.exists(): #If an orders.db already exists it destroys it
    db_reset_confirmation = input("This will delete the entire database. Do you want to proceed?(Yes/No)")
    db_reset_confirmation = db_reset_confirmation.lower()
    if db_reset_confirmation != "yes":
        sys.exit("Canceled: database is safe")
    db_path.unlink()

connection = sqlite3.connect(db_path) #Creates the connection.
connection.execute("PRAGMA foreign_keys = ON;") #Turns On the foreign keys
connection.executescript(db_instructions) #Creates the tables

connection.executemany( #inserts all the products into the products table.
    "INSERT INTO products (SKU, unit, product_name, supplier, stock, kg_per_unit, price) VALUES (?, ?, ?, ?, ?, ?, ?)",
    products
)

connection.executemany( #inserts all the clients into the clients table.
    "INSERT INTO clients (client_name, credit_limit, debt, email) VALUES (?, ?, ?, ?)",
    clients
)

connection.executemany( #inserts all the aliases into the clients product_aliases.
    "INSERT INTO product_aliases (product_id, alias) VALUES (?, ?)",
    aliases
)

connection.commit() #Adds the data to the database

connection.close()

