# Menu: item name -> price in dollars (a dict gives O(1) lookups)
MENU = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00,
}


def main():
    total = 0.0
    while True:
        try:
            item = input("Item: ")
        except EOFError:
            # control-d ends the order; move the cursor to a new line
            print()
            break
        price = get_price(item)
        if price is not None:
            total += price
            print(f"Total: ${total:.2f}")


def get_price(item):
    """Return the price of an item (case-insensitive), or None if not on the menu."""
    return MENU.get(item.strip().title())


if __name__ == "__main__":
    main()
