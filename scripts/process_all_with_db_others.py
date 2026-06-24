from pathlib import Path
from identify_partner import identify_partner
from audit import log_event
from status import update_status
import sqlite3

# =====================================
# DATABASE CONNECTION
# =====================================

conn = sqlite3.connect("../edi.db")
cursor = conn.cursor()

# =====================================
# INBOUND DIRECTORY
# =====================================

inbound = Path("../inbound")

# =====================================
# PROCESS ALL FILES
# =====================================

for file in inbound.glob("*.edi"):

    print("\n" + "=" * 50)

    # ---------------------------------
    # IDENTIFY PARTNER
    # ---------------------------------

    partner = identify_partner(file.name)

    print("Processing File :", file.name)
    print("Partner         :", partner)

    log_event(f"File Received: {file.name}")
    log_event(f"Partner Identified: {partner}")

    # ---------------------------------
    # READ FILE
    # ---------------------------------

    try:

        data = file.read_text(
            encoding="utf-8",
            errors="replace"
        )

    except Exception as e:

        print(f"Error reading file: {e}")

        log_event(
            f"File Read Error: {file.name}"
        )

        continue

    # ---------------------------------
    # SPLIT SEGMENTS
    # ---------------------------------

    segments = data.split("~")

    # ---------------------------------
    # VARIABLES
    # ---------------------------------

    po_number = ""
    buyer = ""
    quantity = 0
    price = 0.0
    sku = ""

    # ---------------------------------
    # PARSE EDI
    # ---------------------------------

    for segment in segments:

        segment = segment.strip()

        if not segment:
            continue

        parts = segment.split("*")

        # -----------------------------
        # BEG
        # -----------------------------

        if parts[0] == "BEG":

            if len(parts) > 3:

                po_number = parts[3]

                update_status(
                    po_number,
                    "PARSED"
                )

        # -----------------------------
        # N1
        # -----------------------------

        elif parts[0] == "N1":

            if len(parts) > 2:

                buyer = parts[2]

        # -----------------------------
        # PO1
        # -----------------------------

        elif parts[0] == "PO1":

            if len(parts) > 7:

                try:

                    quantity = int(parts[2])

                    price = float(parts[4])

                    sku = parts[7]

                except ValueError:

                    print(
                        f"PO1 Parse Error in {file.name}"
                    )

                    log_event(
                        f"PO1 Parse Error: {file.name}"
                    )

                    update_status(
                        po_number,
                        "FAILED"
                    )

                    continue

    # ---------------------------------
    # VALIDATION
    # ---------------------------------

    if not po_number:

        print("Missing PO Number")

        log_event(
            f"Validation Failed: Missing PO Number"
        )

        update_status(
            "UNKNOWN",
            "FAILED"
        )

        continue

    update_status(
        po_number,
        "VALIDATED"
    )

    # ---------------------------------
    # DUPLICATE CHECK
    # ---------------------------------

    cursor.execute(
        """
        SELECT *
        FROM purchase_orders
        WHERE po_number = ?
        """,
        (po_number,)
    )

    existing_po = cursor.fetchone()

    if existing_po:

        print("\nDUPLICATE DETECTED")
        print("PO Number :", po_number)

        log_event(
            f"Duplicate Detected: {po_number}"
        )

        update_status(
            po_number,
            "DUPLICATE"
        )

        with open(
            "../logs/duplicates.log",
            "a"
        ) as log:

            log.write(
                f"Duplicate PO Detected: {po_number}\n"
            )

        continue

    # ---------------------------------
    # STORE ORDER
    # ---------------------------------

    try:

        cursor.execute(
            """
            INSERT INTO purchase_orders(

                partner_name,
                po_number,
                buyer,
                quantity,
                price,
                sku

            )

            VALUES(?,?,?,?,?,?)

            """,
            (
                partner,
                po_number,
                buyer,
                quantity,
                price,
                sku
            )
        )

        conn.commit()

        log_event(
            f"PO Stored: {po_number}"
        )

        update_status(
            po_number,
            "STORED"
        )

        print("\nOrder stored successfully")

    except Exception as e:

        print(
            f"Database Error: {e}"
        )

        log_event(
            f"Database Error: {po_number}"
        )

        update_status(
            po_number,
            "FAILED"
        )

        continue

    # ---------------------------------
    # DISPLAY RESULTS
    # ---------------------------------

    print("\nPURCHASE ORDER DETAILS")
    print("-" * 30)

    print("PO Number :", po_number)
    print("Buyer     :", buyer)
    print("Quantity  :", quantity)
    print("Price     :", price)
    print("SKU       :", sku)

# =====================================
# CLOSE CONNECTION
# =====================================

conn.close()

print("\nAll files processed successfully.")