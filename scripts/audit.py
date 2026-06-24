import sqlite3

def log_event(event):

    conn = sqlite3.connect("../edi.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO audit_log(event)
        VALUES(?)
        """,
        (event,)
    )

    conn.commit()

    conn.close()