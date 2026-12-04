def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if amount < 1 or amount > 10:
        raise ValueError("amount must be from 1 to 10")
    return amount


def sell(stock, title, amount):
    left = stock[title]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[title] = left - amount


def handle_line(stock, line):
    parts = line.split(":")
    if len(parts) != 2:
        raise ValueError("use the format 'title: amount'")
    title = parts[0].strip().lower()
    amount = read_amount(parts[1])
    sell(stock, title, amount)
    sale_record = (title, amount)
    return sale_record


# quick checks
assert read_amount(" 3 ") == 3
assert read_amount("10") == 10

test = {"python": 5, "algebra": 3}
sell(test, "python", 2)
assert test == {"python": 3, "algebra": 3}

test = {"python": 5, "algebra": 3}
assert handle_line(test, " Python : 3") == ("python", 3)
assert test == {"python": 2, "algebra": 3}


# --- main program ---
stock = {"python": 5, "algebra": 3, "physics": 4, "history": 2}
sold = {}
accepted = 0
rejected = 0

while True:
    line = input("Enter a sale: ")
    if line.strip().lower() == "done":
        break

    try:
        sale_record = handle_line(stock, line)
        title, amount = sale_record
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown book {error}")
    else:
        sold[title] = sold.get(title, 0) + amount
        accepted += 1
        print(f"{line} -> sold")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if not sold:
    print("Sold: none")
else:
    print("Sold:")
    for title, amount in sold.items():
        print(f"  {title}: {amount}")
    best_title = max(sold, key=sold.get)
    print(f"Best seller: {best_title} ({sold[best_title]} copies)")

out_of_stock = [title for title, qty in stock.items() if qty == 0]
if out_of_stock:
    print(f"Out of stock: {', '.join(out_of_stock)}")
else:
    print("Out of stock: none")