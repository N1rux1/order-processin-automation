import sqlite3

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