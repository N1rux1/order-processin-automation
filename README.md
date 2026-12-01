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

## Status

Work in progress. Stage 0: repository setup.