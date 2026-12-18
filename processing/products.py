import sqlite3
from difflib import SequenceMatcher

HIGH_LIMIT = 0.9
LOW_LIMIT = 0.6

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
    best_row = None

    for row in aliases:
        alias = row[0]
        score = SequenceMatcher(None, clear_text, alias).ratio()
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

def match_product(text, db_path):
    row, score = find_best_alias(text, db_path) #It returns the best row from the database and the best alias' match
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
            "sku": row[1],
            "product_name": row[2],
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






    