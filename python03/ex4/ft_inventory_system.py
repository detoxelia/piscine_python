import sys


def main() -> None:
    inventory: dict[str, int] = {}

    print("=== Inventory System Analysis ===")

    for argument in sys.argv[1:]:
        parts: list[str] = argument.split(":")

        if len(parts) != 2 or not parts[0] or not parts[1]:
            print(f"Error - invalid parameter '{argument}'")
            continue

        name: str = parts[0]

        if name in inventory:
            print(f"Redundant item '{name}' - discarding")
            continue

        try:
            quantity: int = int(parts[1])
        except ValueError as error:
            print(f"Quantity error for '{name}': {error}")
            continue

        inventory.update({name: quantity})

    print(f"Got inventory: {inventory}")

    items: list[str] = list(inventory.keys())
    print(f"Item list: {items}")

    total: int = sum(inventory.values())
    print(f"Total quantity of the {len(items)} items: {total}")

    if total > 0:
        for item in items:
            percentage: float = round(
                inventory[item] / total * 100, 1
            )
            print(f"Item {item} represents {percentage}%")

    if inventory:
        most: str = items[0]
        least: str = items[0]

        for item in items[1:]:
            if inventory[item] > inventory[most]:
                most = item
            if inventory[item] < inventory[least]:
                least = item

        print(
            f"Item most abundant: {most} "
            f"with quantity {inventory[most]}"
        )
        print(
            f"Item least abundant: {least} "
            f"with quantity {inventory[least]}"
        )

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
