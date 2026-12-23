from processing.products import classify_match, match_product, match_items, get_all_products, add_alias, check_stock
import pytest
import sqlite3
from pathlib import Path

"""
HIGH_LIMIT = 0.9
LOW_LIMIT = 0.6
"""

def test_confident():
    assert classify_match(1.0) == "confident"
def test_confident_limit():
    assert classify_match(0.9) == "confident"
def test_needsreview():
    assert classify_match(0.73) == "needs_review"
def test_needsreview_limit():
    assert classify_match(0.6) == "needs_review"
def test_notfound():
    assert classify_match(0.59) == "not_found"
def test_notfound_limit():
    assert classify_match(0) == "not_found"

@pytest.fixture
def temporal_path(tmp_path):
    path = tmp_path / "bd_test.db"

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

    schema_path = Path(__file__).parent.parent / "database" / "schema.sql"

    db_instructions = schema_path.read_text(encoding="utf-8") #Reads the text form schema.sql

    connection = sqlite3.connect(path) #Creates the connection.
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

    return path

def test_exact_match(temporal_path):
    result = match_product("heno", temporal_path)
    assert result["status"] == "confident"

def test_needsreview_match(temporal_path):
    result = match_product("Alimento paa galina", temporal_path)
    assert result["status"] == "needs_review"

def test_notfound_match(temporal_path):
    result = match_product("Tornillos", temporal_path)
    assert result["status"] == "not_found"
    assert result["sku"] is None
    assert result["original_text"] == "Tornillos"

def test_empty_text(temporal_path):
    result = match_product("", temporal_path)
    assert result["status"] == "not_found"

def test_match_items_keeps_order(temporal_path):
    results = match_items(["heno", "Alimento paa galina", "Tornillos"], temporal_path)
    assert len(results) == 3
    assert results[0]["status"] == "confident"
    assert results[1]["status"] == "needs_review"
    assert results[2]["status"] == "not_found"

def test_empty_list(temporal_path):
    results = match_items([], temporal_path)
    assert results == []

def test_count_products(temporal_path):
    products = get_all_products(temporal_path)
    assert len(products) == 5

def test_products_keeps_order(temporal_path):
    products = get_all_products(temporal_path)
    assert products[0][0] == "SKU-00419"

def test_empty_alias(temporal_path):
    add_alias_result = add_alias("SKU-00419", "", temporal_path)
    assert not add_alias_result

def test_add_alias(temporal_path):
    add_alias_result = add_alias("SKU-00419", "concentrado para cabras", temporal_path)
    assert add_alias_result == True

def test_alias_saved(temporal_path):
    add_alias("SKU-00419", "concentrado para cabras", temporal_path)
    connection = sqlite3.connect(temporal_path)
    alias = connection.execute(
        "SELECT alias FROM product_aliases WHERE alias = ?",
        ("concentrado para cabras",)
    ).fetchone()
    connection.close()

    assert alias is not None

def test_blankspace_alias(temporal_path):
    add_alias_result = add_alias("SKU-00419", " ", temporal_path)
    assert not add_alias_result

def test_characters_limit(temporal_path):
    add_alias_result = add_alias("SKU-00419", "a" * 101, temporal_path)
    assert not add_alias_result

def test_characters_ok(temporal_path):
    add_alias_result = add_alias("SKU-00419", "a" * 100, temporal_path)
    assert add_alias_result

def test_sku_not_exists(temporal_path):
    add_alias_result = add_alias("SKU-43652", "concentrado para cabras", temporal_path)
    assert not add_alias_result

def test_repeated_alias(temporal_path):
    insert = add_alias("SKU-00419", "alimento gallinas", temporal_path)
    repeated_insert = add_alias("SKU-00419", "alimento gallinas", temporal_path)
    assert not repeated_insert
    
def test_sku_not_exists(temporal_path):
    stock = check_stock("83274829", 15, temporal_path)
    assert stock["status"] == False

def test_quantity_overwhelmed(temporal_path):
    stock = check_stock("SKU-00418", 160, temporal_path)
    assert stock["status"] == False

def test_quantity_enough(temporal_path):
    stock = check_stock("SKU-00418", 5, temporal_path)
    assert stock["status"] == True

def test_out_of_stock(temporal_path):
    stock = check_stock("SKU-00421", 13, temporal_path)
    assert stock["status"] == False
    assert stock["message"] == "El producto esta agotado"

