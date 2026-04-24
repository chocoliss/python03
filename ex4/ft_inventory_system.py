import sys


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")

    args = sys.argv

    inventory = {}

    for arg in args[1:]:
        try:
            key, value = arg.split(":")
        except ValueError:
            print(f"Error - invalid parameter '{arg}'")
            continue

        try:
            quantity = int(value)
        except ValueError:
            print(
                f"Quantity error for '{key}': invalid literal "
                f"for int() with base 10: '{value}'"
            )
            continue

        if key in inventory:
            print(f"Redundant item '{key}' - discarding")
            continue

        inventory[key] = quantity

    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")

    total = 0
    for q in inventory.values():
        total += q

    print(f"Total quantity of the {len(inventory)} items: {total}")

    max_q = None
    min_q = None
    max_name = ""
    min_name = ""

    for item in inventory:
        q = inventory[item]
        if total > 0:
            percent = round((q * 100) / total, 1)
        else:
            percent = 0
        print(f"Item {item} represents {percent}%")

        if max_q is None or q > max_q:
            max_q = q
            max_name = item

        if min_q is None or q < min_q:
            min_q = q
            min_name = item

    print(f"Item most abundant: {max_name} with quantity {max_q}")
    print(f"Item least abundant: {min_name} with quantity {min_q}")

    inventory.update({'magic_item': 1})
    print(f"Updated inventory: {inventory}")
