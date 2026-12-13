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
    total = 0
    while True:
        try:
            item = get_item()
            if item in MENU:
                total += MENU[item]
                print_total(total)
        except EOFError:
            print()
            break


def get_item():
    return input("Item: ").title()


def print_total(total):
    print(f"Total: ${total:.2f}")


if __name__ == "__main__":
    main()
