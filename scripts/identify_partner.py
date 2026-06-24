def identify_partner(filename):

    filename = filename.upper()

    if filename.startswith("ABC"):
        return "ABC_RETAIL"

    elif filename.startswith("XYZ"):
        return "XYZ_STORES"

    elif filename.startswith("MEGA"):
        return "MEGAMART"

    return "UNKNOWN"


if __name__ == "__main__":

    print(identify_partner("ABC_PO850.edi"))
    print(identify_partner("XYZ_PO850.edi"))
    print(identify_partner("MEGA_PO850.edi"))