from pathlib import Path
from identify_partner import identify_partner
from audit import log_event
from status import update_status

import sqlite3
import shutil

from datetime import datetime

# =====================================
# DATABASE CONNECTION
# =====================================

conn = sqlite3.connect("../edi.db")
cursor = conn.cursor()

# =====================================
# DIRECTORIES
# =====================================

inbound = Path("../inbound")
archive = Path("../archive")

archive.mkdir(exist_ok=True)

# =====================================
# PROCESS FILES
# =====================================

for file in inbound.glob("*.edi"):

    print("\n" + "=" * 50)

    partner = identify_partner(file.name)

    print("Processing File :", file.name)
    print("Partner         :", partner)

    log_event(f"File Received: {file.name}")
    log_event(f"Partner Identified: {partner}")

    try:

        data = file.read_text(
            encoding="utf-8",
            errors="replace"
        )

    except Exception as e:

        print(f"File Read Error: {e}")

        log_event(
            f"File Read Error: {file.name}"
        )

        continue

    segments = data.split("~")

    po_number = ""
    buyer = ""
    quantity = 0
    price = 0.0
    sku = ""

    # =================================
    # PARSE EDI
    # =================================

    for segment in segments:

        segment = segment.strip()

        if not segment:
            continue

        parts = segment.split("*")

        if parts[0] == "BEG":

            if len(parts) > 3:

                po_number = parts[3]

                update_status(
                    po_number,
                    "PARSED"
                )

        elif parts[0] == "N1":

            if len(parts) > 2:

                buyer = parts[2]

        elif parts[0] == "PO1":

            if len(parts) > 7:

                try:

                    quantity = int(parts[2])

                    price = float(parts[4])

                    sku = parts[7]

                except ValueError:

                    print(
                        f"PO1 Parse Error: {file.name}"
                    )

                    log_event(
                        f"PO1 Parse Error: {file.name}"
                    )

                    update_status(
                        po_number,
                        "FAILED"
                    )

                    continue

    # =================================
    # VALIDATION
    # =================================

    if not po_number:

        print("Missing PO Number")

        log_event(
            "Validation Failed: Missing PO Number"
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

    # =================================
    # DUPLICATE CHECK
    # =================================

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
                f"{datetime.now()} - Duplicate PO Detected: {po_number}\n"
            )

        # Archive duplicate file also

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        archive_name = (
            f"{file.stem}_{timestamp}{file.suffix}"
        )

        shutil.move(
            str(file),
            str(archive / archive_name)
        )

        print(
            f"Duplicate archived as {archive_name}"
        )

        continue

    # =================================
    # STORE ORDER
    # =================================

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

    # =================================
    # ARCHIVE FILE
    # =================================

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    archive_name = (
        f"{file.stem}_{timestamp}{file.suffix}"
    )

    shutil.move(
        str(file),
        str(archive / archive_name)
    )

    print(
        f"Archived: {archive_name}"
    )

    update_status(
        po_number,
        "ARCHIVED"
    )

    log_event(
        f"File Archived: {archive_name}"
    )

    # =================================
    # DISPLAY DETAILS
    # =================================

    print("\nPURCHASE ORDER DETAILS")
    print("-" * 30)

    print("PO Number :", po_number)
    print("Buyer     :", buyer)
    print("Quantity  :", quantity)
    print("Price     :", price)
    print("SKU       :", sku)

# =====================================
# CLOSE DATABASE
# =====================================

conn.close()

print("\nAll files processed successfully.")