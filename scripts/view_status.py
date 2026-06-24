import sqlite3

conn = sqlite3.connect("../edi.db")

cursor = conn.cursor()

cursor.execute("""
SELECT
po_number,
status,
status_date
FROM transaction_status
ORDER BY id DESC
""")

rows = cursor.fetchall()

print("\nTRANSACTION STATUS")
print("=" * 80)

for row in rows:

    print(row)

conn.close()