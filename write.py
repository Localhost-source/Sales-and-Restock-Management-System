PRODUCT_FILE = "products.txt"

# Trim whitespace helper if needed for parsing
def trim_whitespace(s):
    result = ""
    for ch in s:
        if ch not in "\n\r\t ":
            result = result + ch
    return result

# Save the current product list back to file
def save_products(products):
    try:
        with open(PRODUCT_FILE, "w") as f:
            for p in products:
                line = p['name'] + ", " + p['brand'] + ", " + str(p['qty']) + ", " + ("%.2f" % p['cost']) + ", " + p['origin'] + "\n"
                f.write(line)
        print("Saved " + str(len(products)) + " products to " + PRODUCT_FILE)
    except Exception as e:
        print("Error saving products:", e)
        raise

# Write invoice lines to a timestamped file
def write_invoice(filename, lines):
    try:
        with open(filename, "w") as inv:
            for ln in lines:
                inv.write(ln + "\n")
        print("Invoice '" + filename + "' created successfully.")
    except Exception as e:
        print("Error writing invoice '" + filename + "':", e)
        raise