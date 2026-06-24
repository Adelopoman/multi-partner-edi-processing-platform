import sqlite3

def update_status(po_number, status):

    conn = sqlite3.connect("../edi.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO transaction_status(
            po_number,
            status
        )
        VALUES(?,?)
        """,
        (
            po_number,
            status
        )
    )

    conn.commit()

    conn.close()