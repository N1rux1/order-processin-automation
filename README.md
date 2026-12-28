# Order Processing Automation

Automation project that turns unstructured customer orders (emails and PDFs) into validated orders registered in an ERP system, inspired by the animal nutrition use case.

## Goal

Replace the manual workflow of reading an order, converting units, checking stock and credit, and typing it into the ERP with an automated pipeline.

## Tech stack

- UiPath Studio and Orchestrator (RPA and orchestration)
- Python (extraction, unit normalization, validation rules)
- Claude API (understanding unstructured orders)
- SQLite (product catalog, customers, order history)
- Flask (Mock ERP that simulates the target system)

## Project structure

```
database/   SQLite schema and seed script
erp/        Flask Mock ERP (inventory page and order form)
processing/ Order processing logic: unit conversion, fuzzy product matching,
            client lookup, stock/credit validation, PDF text extraction
tests/      pytest suite (throwaway DB per test, never the real one)
```

## How to run

Requires Python 3.

1. Create and activate a virtual environment, then install dependencies:

   ```
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Create the database with test data (this deletes and recreates `database/orders.db`):

   ```
   python database/init_db.py
   ```

3. Start the Mock ERP:

   ```
   python erp/app.py
   ```

4. Open the pages in your browser:

   - `http://127.0.0.1:5000/inventory` shows the product stock.
   - `http://127.0.0.1:5000/orders/new` is the order entry form.

## Mock ERP rules

An order is accepted only if:

- The client exists (looked up by email).
- The product exists (looked up by SKU).
- The quantity is a positive number.
- There is enough stock.
- The order total fits within the client's available credit.

When an order is accepted, it is saved with its items, the product stock decreases, and the client's debt increases, all in a single transaction.

## Status

- [x] Stage 0: Repository setup
- [x] Stage 1: Database (SQLite schema and seed data)
- [x] Stage 2: Mock ERP (Flask)
- [x] Stage 3: Python extraction and business logic
  - Fuzzy product matching against known aliases, with a confidence score and a
    human-review status for uncertain matches
  - Learning new aliases once a human confirms a match
  - Client lookup by email, stock and credit validation, unit conversion
  - PDF order text extraction
- [ ] Stage 4: LLM integration
- [ ] Stage 5: UiPath REFramework bot
- [ ] Stage 6: Testing and documentation