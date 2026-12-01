CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    SKU TEXT NOT NULL UNIQUE,
    unit TEXT NOT NULL,
    product_name TEXT NOT NULL,
    supplier TEXT,
    stock INTEGER,
    kg_per_unit DECIMAL(10, 2) NOT NULL,
    price DECIMAL(10, 2)
);

CREATE TABLE clients (
    id INTEGER PRIMARY KEY,
    client_name TEXT NOT NULL,
    credit_limit DECIMAL (10, 2),
    debt DECIMAL(10, 2),
    email TEXT UNIQUE
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    client_id INTEGER NOT NULL,
    order_date DATETIME,
    FOREIGN KEY (client_id) REFERENCES clients(id)
);

CREATE TABLE order_items (
    id INTEGER PRIMARY KEY,
    product_id INTEGER NOT NULL,
    order_id INTEGER NOT NULL,
    amount INTEGER NOT NULL,
    unit_price DECIMAL(10, 2),
    FOREIGN KEY (product_id) REFERENCES products(id),
    FOREIGN KEY (order_id) REFERENCES orders(id)
);

CREATE TABLE product_aliases (
    id INTEGER PRIMARY KEY,
    product_id INTEGER NOT NULL,
    alias TEXT UNIQUE NOT NULL,
    FOREIGN KEY (product_id) REFERENCES products(id)
);