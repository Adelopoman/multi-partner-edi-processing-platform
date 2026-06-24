import sqlite3

conn = sqlite3.connect("../edi.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS purchase_orders(

id INTEGER PRIMARY KEY,

partner_name TEXT,

po_number TEXT,

buyer TEXT,

quantity INTEGER,

price REAL,

sku TEXT

)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS audit_log(

id INTEGER PRIMARY KEY,

event TEXT,

event_date DATETIME DEFAULT CURRENT_TIMESTAMP

)
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS transaction_status(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    po_number TEXT,

    status TEXT,

    status_date DATETIME DEFAULT CURRENT_TIMESTAMP

)
""")
conn.commit()

conn.close()

print("Database created")