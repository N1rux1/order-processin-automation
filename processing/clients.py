import sqlite3

def find_client(email, db_path):
    email = email.strip().lower()
    connection = sqlite3.connect(db_path)
    try:
        client = connection.execute(
            "SELECT id, client_name, credit_limit, debt, email FROM clients WHERE email = ?",
            (email,)
        ).fetchone()
    finally:
        connection.close()
    return client