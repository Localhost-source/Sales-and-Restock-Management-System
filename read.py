PRODUCT_FILE = "products.txt"

# Trim whitespace helper reused in this module
def trim_whitespace(s):
    result = ""
    for ch in s:
        if ch not in "\n\r\t ":
            result = result + ch
    return result

# Load product list from file into memory
def load_products():
    products = []
    try:
        with open(PRODUCT_FILE, "r") as f:
            for line in f:
                cleaned = trim_whitespace(line)
                if cleaned == "":
                    continue  # skip empty lines
                parts = cleaned.split(",")
                # Parse each field with whitespace removed
                name = trim_whitespace(parts[0])
                brand = trim_whitespace(parts[1])
                qty = int(trim_whitespace(parts[2]))
                cost = float(trim_whitespace(parts[3]))
                origin = trim_whitespace(parts[4])
                products.append({
                    'name': name,
                    'brand': brand,
                    'qty': qty,
                    'cost': cost,
                    'origin': origin
                })
        print("Loaded " + str(len(products)) + " products from " + PRODUCT_FILE)
    except FileNotFoundError:
        print("Error: '" + PRODUCT_FILE + "' not found.")
        raise
    except Exception as e:
        print("Error reading products:", e)
        raise
    return products
