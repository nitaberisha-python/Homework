
def calculate_sale_total(sale):
    return sale["price"] * sale["quantity"]


def calculate_revenue(sales):
    total = 0

    for sale in sales:
        total = total + calculate_sale_total(sale)

    return total


def find_best_sale(sales):
    best = sales[0]

    for sale in sales:
        sale_total = calculate_sale_total(sale)
        best_total = calculate_sale_total(best)

        if sale_total > best_total:
            best = sale

    return best


sales = []

try:
    with open("sales.csv", "r", encoding="utf-8") as file:
        lines = file.readlines()

    for line in lines[1:]:
        data = line.strip().split(",")

        sale = {
            "product": data[0],
            "price": float(data[1]),
            "quantity": int(data[2])
        }

        sales.append(sale)

    print("SALES REPORT")

    for sale in sales:
        total = calculate_sale_total(sale)

        print(sale["product"], "-", sale["quantity"], "x", sale["price"], "=", total)

    print("Total Revenue:", calculate_revenue(sales))

    best = find_best_sale(sales)

    print("Best Sale:", best["product"], "-", calculate_sale_total(best))

except FileNotFoundError:
    print("The file was not found.")

except ValueError:
    print("Invalid numbers in the file.")
