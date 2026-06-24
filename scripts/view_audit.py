import sqlite3

conn = sqlite3.connect("../edi.db")

cursor = conn.cursor()

cursor.execute("""
SELECT
id,
event,
event_date
FROM audit_log
ORDER BY id DESC
""")

rows = cursor.fetchall()

print("\nAUDIT LOG")
print("=" * 80)

for row in rows:

    print(row)

conn.close()