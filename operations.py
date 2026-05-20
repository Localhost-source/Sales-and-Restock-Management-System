import time
import re
from math import floor
from write import save_products, write_invoice

# Trim whitespace helper for user inputs
def trim_whitespace(s):
    result = ""
    for ch in s:
        if ch not in "\n\r\t ":
            result = result + ch
    return result

# Return timestamp string for invoice filenames
def timestamp():
    return time.strftime("%Y%m%d_%H%M%S")

# Calculate how many free items based on 'buy 3, get 1 free'
def calculate_free_units(qty):
    return floor(qty / 3)

# Handle the sale transaction process
def process_sale(products):
    # Get valid customer name
    while True:
        customer = trim_whitespace(input("Customer name: "))
        if re.match("^[A-Za-z ]+$", customer):
            break
        print("Invalid name. Use letters and spaces only.")

    # Get valid contact number
    while True:
        contact = trim_whitespace(input("Customer contact (7-15 digits): "))
        if re.match("^[0-9]{7,15}$", contact):
            break
        print("Invalid contact. Enter 7-15 digits.")

    print("\nEnter product numbers to purchase; blank to finish.")
    basket = []
    # Collect items until user finishes
    while True:
        idx = trim_whitespace(input("Product # (or Enter to finish): "))
        if idx == "":
            break
        try:
            i = int(idx) - 1
            qty = int(trim_whitespace(input(" Quantity to buy: ")))
            prod = products[i]
            if qty <= 0 or qty > prod['qty']:
                print("Invalid quantity. Available: " + str(prod['qty']))
                continue
            basket.append((i, qty))
        except:
            print("Invalid selection; please try again.")

    if len(basket) == 0:
        print("No items selected.")
        return

    ts = timestamp()
    filename = "sale_" + ts + ".txt"
    headers = ["Item", "Brand", "Bought", "Free", "UnitPrice", "Subtotal"]
    widths = [20, 15, 8, 6, 12, 12]
    # Build table separator for invoice
    sep = "+"
    for w in widths:
        sep = sep + "-" * w + "+"

    lines = [sep,
             "| SALE INVOICE " + ts + " |".center(sum(widths) + len(widths) - 1),
             sep,
             "| Customer: " + customer + " | Contact: " + contact + " |".ljust(sum(widths) + len(widths) - 1) + "|",
             sep]

    # Add header row
    header_row = "|"
    for i in range(len(headers)):
        h = headers[i]
        w = widths[i]
        header_row = header_row + " " + h + " " * (w - 1 - len(h)) + "|"
    lines.append(header_row)
    lines.append(sep)

    total_amount = 0.0
    # Process each item in basket
    for i, qty in basket:
        prod = products[i]
        free = calculate_free_units(qty)
        unit_price = prod['cost'] * 2
        subtotal = qty * unit_price
        prod['qty'] = prod['qty'] - (qty + free)
        total_amount = total_amount + subtotal

        row_cells = [prod['name'], prod['brand'], str(qty), str(free), "Rs. %.2f" % unit_price, "Rs. %.2f" % subtotal]
        row = "|"
        for j in range(len(row_cells)):
            c = row_cells[j]
            w = widths[j]
            row = row + " " + c + " " * (w - 1 - len(c)) + "|"
        lines.extend([row, sep])

    # Add total line at bottom of invoice
    total_line = " TOTAL AMOUNT: Rs. %.2f " % total_amount
    lines.extend(["|" + total_line.center(sum(widths) + len(widths) - 1) + "|", sep])

    write_invoice(filename, lines)  # Save invoice file
    save_products(products)        # Update inventory file

    # Print invoice to console
    for ln in lines:
        print(ln)
    print("Sale complete. Invoice saved: " + filename + "\n")

# Handle the restock transaction process
def process_restock(products):
    while True:
        supplier = trim_whitespace(input("Supplier name: "))
        if re.match("^[A-Za-z ]+$", supplier):
            break
        print("Invalid name. Use letters and spaces only.")

    print("\nEnter product numbers to restock; blank to finish.")
    restocks = []
    while True:
        idx = trim_whitespace(input("Product # (or Enter to finish): "))
        if idx == "":
            break
        try:
            i = int(idx) - 1
            qty = int(trim_whitespace(input(" Quantity to add: ")))
            if qty <= 0:
                print("Quantity must be positive.")
                continue
            prod = products[i]
            raw_cost = trim_whitespace(input(" New cost (Enter to keep Rs. %.2f): " % prod['cost']))
            new_cost = prod['cost']
            if raw_cost != "":
                new_cost = float(raw_cost)
            restocks.append((i, qty, new_cost))
        except:
            print("Invalid selection; please try again.")

    if len(restocks) == 0:
        print("No items selected.")
        return

    ts = timestamp()
    filename = "restock_" + ts + ".txt"
    headers = ["Item", "Brand", "Added", "UnitCost", "Subtotal"]
    widths = [20, 15, 8, 12, 12]
    sep = "+"
    for w in widths:
        sep = sep + "-" * w + "+"

    lines = [sep,
            "| RESTOCK INVOICE " + ts + " |".center(sum(widths) + len(widths) - 1),
            sep,
            "| Supplier: " + supplier + " |".ljust(sum(widths) + len(widths) - 1) + "|",
            sep]

    header_row = "|"
    for i in range(len(headers)):
        h = headers[i]
        w = widths[i]
        header_row = header_row + " " + h + " " * (w - 1 - len(h)) + "|"
    lines.extend([header_row, sep])

    total_cost = 0.0
    for i, qty, cost in restocks:
        prod = products[i]
        prod['qty'] = prod['qty'] + qty
        prod['cost'] = cost
        subtotal = qty * cost
        total_cost = total_cost + subtotal

        row_cells = [prod['name'], prod['brand'], str(qty), "Rs. %.2f" % cost, "Rs. %.2f" % subtotal]
        row = "|"
        for j in range(len(row_cells)):
            c = row_cells[j]
            w = widths[j]
            row = row + " " + c + " " * (w - 1 - len(c)) + "|"
        lines.extend([row, sep])

    total_line = " TOTAL COST: Rs. %.2f " % total_cost
    lines.extend(["|" + total_line.center(sum(widths) + len(widths) - 1) + "|", sep])

    write_invoice(filename, lines)
    save_products(products)

    for ln in lines:
        print(ln)
    print("Restock complete. Invoice saved: " + filename + "\n")
