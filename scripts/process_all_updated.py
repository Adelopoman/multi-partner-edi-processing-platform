from pathlib import Path
from identify_partner import identify_partner

# Location of inbound EDI files
inbound = Path("../inbound")

# Process all EDI files
for file in inbound.glob("*.edi"):

    print("\n" + "=" * 50)

    partner = identify_partner(file.name)

    print("Processing File :", file.name)
    print("Partner         :", partner)

    # Read EDI file
    data = file.read_text(encoding="utf-8", errors="replace")

    # Debug raw data
    print("\nRAW DATA:")
    print(repr(data))

    # Split segments
    segments = data.split("~")

    # Debug segments
    print("\nSEGMENTS:")
    print(segments)

    # Variables
    po_number = ""
    buyer = ""
    quantity = 0
    price = 0.0
    sku = ""

    # Parse segments
    for segment in segments:

        segment = segment.strip()

        if not segment:
            continue

        print("\nSEGMENT:", segment)

        parts = segment.split("*")

        print("PARTS:", parts)

        # BEG Segment
        if parts[0] == "BEG":

            if len(parts) > 3:
                po_number = parts[3]
                print("Found PO Number:", po_number)

        # N1 Segment
        elif parts[0] == "N1":

            if len(parts) > 2:
                buyer = parts[2]
                print("Found Buyer:", buyer)

        # PO1 Segment
        elif parts[0] == "PO1":

            if len(parts) > 7:

                try:
                    quantity = int(parts[2])
                    price = float(parts[4])
                    sku = parts[7]

                    print("Found Quantity:", quantity)
                    print("Found Price:", price)
                    print("Found SKU:", sku)

                except ValueError as e:
                    print("PO1 Parsing Error:", e)

    # Display extracted data
   # print("\nPURCHASE ORDER DETAILS")
    #print("-" * 30)

    #print("PO Number :", po_number)
    #print("Buyer     :", buyer)
    #print("Quantity  :", quantity)
    #print("Price     :", price)
    #print("SKU       :", sku)

print("\nAll files processed successfully.")