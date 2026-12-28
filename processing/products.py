import sqlite3
from difflib import SequenceMatcher

HIGH_LIMIT = 0.9
LOW_LIMIT = 0.6
MAX_ALIAS_LENGTH = 100

def find_product(text, db_path):
    clean_text = text.strip().lower()
    connection = sqlite3.connect(db_path)
    product = connection.execute(
        """
        SELECT products.SKU, products.product_name
        FROM product_aliases
        JOIN products ON products.id = product_aliases.product_id
        WHERE product_aliases.alias = ?  
        """,
        (clean_text,)
    ).fetchone()
    connection.close()
    return product

def get_all_aliases(db_path):
    connection = sqlite3.connect(db_path)
    aliases = connection.execute(
        """
        SELECT product_aliases.alias, products.SKU, products.product_name
        FROM product_aliases
        JOIN products ON products.id = product_aliases.product_id
        """
    ).fetchall()
    connection.close()
    return aliases

def find_best_alias(text, db_path):
    clear_text = text.strip().lower()
    aliases = get_all_aliases(db_path)
    best_score = 0
    best_id = None

    for id in aliases:
        alias = id[0]
        score = SequenceMatcher(None, clear_text, alias).ratio()
        if score > best_score:
            best_score = score
            best_id = id
    return best_id, best_score

def classify_match(score):
    if score >= HIGH_LIMIT:
        return "confident"
    if score >= LOW_LIMIT:
        return "needs_review"
    return "not_found"

def match_product(text, db_path):
    id, score = find_best_alias(text, db_path) #It returns the best id from the database and the best alias' match
    match_status = classify_match(score) #returns the level of confidence depending on the score
    if match_status == "not_found":
        result = {
                "original_text": text,
                "sku": None,
                "product_name": None,
                "score": None,
                "status": match_status
            }
    else:
        result = {
            "original_text": text,
            "sku": id[1],
            "product_name": id[2],
            "score": score,
            "status": match_status
        }
    return result

def match_items(texts, db_path):
    results = []
    for text in texts:
        result = match_product(text, db_path)
        results.append(result)
    return results

def get_all_products(db_path):
    connection = sqlite3.connect(db_path)
    products = connection.execute(
        """
        SELECT SKU, product_name FROM products ORDER BY product_name COLLATE NOCASE
        """
    ).fetchall()
    connection.close()
    return products

def add_alias(sku, alias, db_path):

    alias = alias.strip().lower()

    if alias == "":
        return False
    elif len(alias) > MAX_ALIAS_LENGTH:
        return False
    
    connection = sqlite3.connect(db_path)

    try:
        id = connection.execute(
            "SELECT id FROM products WHERE SKU = ?",
            (sku,)
        ).fetchone()
        if id is None:
            return False

        product_id = id[0]

        connection.execute(
            "INSERT INTO product_aliases (product_id, alias) VALUES (?, ?)",
            (product_id, alias)
        )

        connection.commit()
    except sqlite3.IntegrityError:
        return False
    finally:
        connection.close()
    return True

def check_stock(sku, quantity, db_path):

    connection = sqlite3.connect(db_path)
    try:
        product = connection.execute(
            "SELECT product_name, stock FROM products WHERE SKU == ?",
            (sku,)
        ).fetchone()
        if product is None:
            result = {
                "product": None,
                "sku": sku,
                "quantity": quantity,
                "stock": None,
                "status": False,
                "message": "Producto no encontrado"
                } 
        elif product[1] != 0:
            if quantity <= product[1]:
                result = {
                    "product": product[0],
                    "sku": sku,
                    "quantity": quantity,
                    "stock": product[1],
                    "status": True,
                    "message": "Stock suficiente"
                } 
            else:
                result = {
                    "product": product[0],
                    "sku": sku,
                    "quantity": quantity,
                    "stock": product[1],
                    "status": False,
                    "message": f"Stock insuficiente, solo hay {product[1]} unidades en inventario."
                } 
        else:
            result = {
                "product": product[0],
                "sku": sku,
                "quantity": quantity,
                "stock": product[1],
                "status": False,
                "message": "El producto esta agotado"
                } 
    finally:
        connection.close()
    return result


    
        