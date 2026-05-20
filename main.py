from read import load_products
from operations import process_sale, process_restock

# Trim all whitespace characters from a string
# including spaces, tabs, and newlines
def trim_whitespace(s):
    result = ""
    for ch in s:
        if ch not in "\n\r\t ":
            result = result + ch
    return result

# Display the inventory in a table format
# with headers and separators
def display_products(products):
    headers = ["#", "Name", "Brand", "Qty", "Cost", "Origin"]
    widths = [4, 20, 15, 8, 12, 15]

    # Build and print the table separator line
    sep = "+"
    for w in widths:
        sep = sep + "-" * w + "+"
    print(sep)

    # Construct and print the header row
    header_row = "|"
    for i in range(len(headers)):
        h = headers[i]
        w = widths[i]
        padding = w - 1 - len(h)
        header_row = header_row + " " + h + " " * padding + "|"
    print(header_row)
    print(sep)

    # Print each product row with proper alignment
    for index in range(len(products)):
        p = products[index]
        row_data = [str(index+1), p['name'], p['brand'], str(p['qty']), "Rs. %.2f" % p['cost'], p['origin']]
        row = "|"
        for j in range(len(row_data)):
            c = row_data[j]
            w = widths[j]
            padding = w - 1 - len(c)
            row = row + " " + c + " " * padding + "|"
        print(row)
        print(sep)

# Print the main menu options for user actions
def display_menu():
    
    print("\nMenu:")
    print(" 1. Sale")
    print(" 2. Restock")
    print(" 3. Exit")

# Main loop: load inventory, handle user choices
def main():
    try:
        products = load_products()  # load product data from file
    except Exception:
        return  # exit if loading fails

    while True:
        display_products(products)  # show current stock
        display_menu()             # show options
        raw = input("Select option (1-3): ")
        choice = trim_whitespace(raw)

        if choice == '1':
            process_sale(products)  # handle selling items
        elif choice == '2':
            process_restock(products)  # handle restocking items
        elif choice == '3':
            print("Goodbye!")
            break  # exit program
        else:
            print("Invalid choice; please select 1, 2, or 3.")

if __name__ == "__main__":
    main()
