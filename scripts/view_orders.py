import sqlite3

conn = sqlite3.connect("../edi.db")

cursor = conn.cursor()

cursor.execute(
    """
    SELECT *
    FROM purchase_orders
    """
)

rows = cursor.fetchall()

print("\nPURCHASE ORDERS")
print("=" * 80)

for row in rows:
    print(row)

conn.close()