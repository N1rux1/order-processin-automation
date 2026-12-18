import sqlite3
from difflib import SequenceMatcher

HIGH_LIMIT = 0.9
LOW_LIMIT = 0.6

def find_product(description, db_path):
    clean_description = description.strip().lower()
    connection = sqlite3.connect(db_path)
    product = connection.execute(
        """
        SELECT products.SKU, products.product_name
        FROM product_aliases
        JOIN products ON products.id = product_aliases.product_id
        WHERE product_aliases.alias = ?  
        """,
        (clean_description,)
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

def find_best_alias(description, db_path):
    clear_description = description.strip().lower()
    aliases = get_all_aliases(db_path)
    best_score = 0
    best_row = None

    for row in aliases:
        alias = row[0]
        score = SequenceMatcher(None, clear_description, alias).ratio()
        if score > best_score:
            best_score = score
            best_row = row
    return best_row, best_score

def classify_match(score):
    if score >= HIGH_LIMIT:
        return "confident"
    if score >= LOW_LIMIT:
        return "needs_review"
    return "not_found"


    