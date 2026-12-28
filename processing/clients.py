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

def check_credit(client_id, total, db_path):
    connection = sqlite3.connect(db_path)
    try:
        client = connection.execute(
            "SELECT client_name, credit_limit, debt FROM clients WHERE id = ?",
            (client_id,)
        ).fetchone()
        if client is None:
            result = {
                "client": None,
                "client_id": client_id,
                "total": total,
                "status": False,
                "message": "Cliente no encontrado",
                "credit_limit": None,
                "debt": None
            }
        elif client[2] + total <= client[1]:
            result = {
            "client": client[0],
            "client_id": client_id,
            "total": total,
            "status": True,
            "message": "Saldo suficiente. Aprobado.",
            "credit_limit": client[1],
            "debt":  client[2]
        }
        else:
            result = {
                "client": client[0],
                "client_id": client_id,
                "total": total,
                "status": False,
                "message": "Saldo insuficiente, excede su credito actual.",
                "credit_limit": client[1],
                "debt":  client[2]
            }
    finally:
        connection.close()
    return result