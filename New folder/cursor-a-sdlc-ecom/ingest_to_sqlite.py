import pandas as pd
import sqlite3
import os

# Read all CSVs from data/
segment_taxonomy_df = pd.read_csv('data/segment_taxonomy.csv')
product_master_df = pd.read_csv('data/product_master.csv')
client_directory_df = pd.read_csv('data/client_directory.csv')
transaction_log_df = pd.read_csv('data/transaction_log.csv')
transaction_details_df = pd.read_csv('data/transaction_details.csv')

# Create SQLite DB
conn = sqlite3.connect('ecommerce.db')
cursor = conn.cursor()

# Enable foreign keys
cursor.execute('PRAGMA foreign_keys = ON')

# Create tables with foreign key constraints
cursor.execute('''
CREATE TABLE IF NOT EXISTS segment_taxonomy (
    segment_id INTEGER PRIMARY KEY,
    segment_name TEXT NOT NULL,
    parent_segment_id INTEGER,
    FOREIGN KEY (parent_segment_id) REFERENCES segment_taxonomy(segment_id)
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS product_master (
    product_id INTEGER PRIMARY KEY,
    sku TEXT NOT NULL,
    name TEXT NOT NULL,
    segment_id INTEGER NOT NULL,
    price REAL NOT NULL,
    cost REAL NOT NULL,
    weight_kg REAL NOT NULL,
    created_at TEXT NOT NULL,
    FOREIGN KEY (segment_id) REFERENCES segment_taxonomy(segment_id)
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS client_directory (
    client_id INTEGER PRIMARY KEY,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT NOT NULL,
    address TEXT NOT NULL,
    city TEXT NOT NULL,
    state TEXT NOT NULL,
    postal_code TEXT NOT NULL,
    country TEXT NOT NULL,
    signup_date TEXT NOT NULL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS transaction_log (
    transaction_id INTEGER PRIMARY KEY,
    client_id INTEGER NOT NULL,
    transaction_date TEXT NOT NULL,
    payment_method TEXT NOT NULL,
    status TEXT NOT NULL,
    transaction_total REAL NOT NULL,
    FOREIGN KEY (client_id) REFERENCES client_directory(client_id)
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS transaction_details (
    detail_id INTEGER PRIMARY KEY,
    transaction_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price REAL NOT NULL,
    line_total REAL NOT NULL,
    FOREIGN KEY (transaction_id) REFERENCES transaction_log(transaction_id),
    FOREIGN KEY (product_id) REFERENCES product_master(product_id)
)
''')

# Insert all data
segment_taxonomy_df.to_sql('segment_taxonomy', conn, if_exists='append', index=False)
product_master_df.to_sql('product_master', conn, if_exists='append', index=False)
client_directory_df.to_sql('client_directory', conn, if_exists='append', index=False)
transaction_log_df.to_sql('transaction_log', conn, if_exists='append', index=False)
transaction_details_df.to_sql('transaction_details', conn, if_exists='append', index=False)

# Create indexes
cursor.execute('CREATE INDEX IF NOT EXISTS idx_segment_id ON product_master(segment_id)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_client_id ON transaction_log(client_id)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_transaction_id ON transaction_details(transaction_id)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_product_id ON transaction_details(product_id)')

conn.commit()
conn.close()

print("Ingest complete")

