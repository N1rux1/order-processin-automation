import sqlite3
from pathlib import Path

folder = Path(__file__).parent #Obtains the correct path
db_path = folder / "orders.db" #Unites the path + file's name to create the db
schema_path = folder / "schema.sql"

db_instructions = schema_path.read_text(encoding="utf-8") #Reads the text form schema.sql

if db_path.exists(): #If an orders.db already exists it destroys it
    db_path.unlink()

connection = sqlite3.connect(db_path) #Creates the connection.
connection.execute("PRAGMA foreign_keys = ON;") #Turns On the foreign keys
connection.executescript(db_instructions) #Creates the tables


connection.close()

