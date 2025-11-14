# Cursor A-SDLC Ecommerce Project

## Project Overview

This project is a complete ecommerce data pipeline that includes:
- Synthetic ecommerce data (products, clients, transactions)
- Data ingestion to SQLite database
- SQL queries for analysis

## Project Structure

```
cursor-a-sdlc-ecom/
├── data/
│   ├── product_master.csv
│   ├── segment_taxonomy.csv
│   ├── client_directory.csv
│   ├── transaction_log.csv
│   └── transaction_details.csv
├── ingest_to_sqlite.py
├── queries.sql
├── README.md
└── .gitignore
```

## Prerequisites

- Python 3.x
- pandas library (install with: `pip install pandas`)

## Setup

1. Install required dependencies:
   ```bash
   pip install pandas
   ```

## Running the Project

### Data Ingestion

To ingest CSV files into SQLite database:

```bash
python ingest_to_sqlite.py
```

This will:
- Read all CSV files from the `data/` directory
- Create SQLite database `ecommerce.db`
- Create tables with foreign key constraints
- Insert all data
- Create indexes on key columns

### Running SQL Queries

To execute the SQL queries:

```bash
sqlite3 ecommerce.db < queries.sql
```

The queries include:
1. **JOIN Query**: Returns comprehensive client, transaction, product, and segment information
2. **Revenue Per Client**: Returns total revenue per client for completed transactions

## Database Schema

- **segment_taxonomy**: Product categories and segments
- **product_master**: Product information with segment references
- **client_directory**: Client/customer information
- **transaction_log**: Transaction records
- **transaction_details**: Individual line items for each transaction

All tables have proper foreign key relationships and indexes for optimal query performance.

## CSV Files Summary

- **segment_taxonomy.csv**: 18 rows (product segments)
- **product_master.csv**: 18 rows (products)
- **client_directory.csv**: 15 rows (clients)
- **transaction_log.csv**: 19 rows (transactions)
- **transaction_details.csv**: 21 rows (transaction line items)

