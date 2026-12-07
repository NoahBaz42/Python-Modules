#!/usr/bin/env python3
import sys


def parsing() -> dict[str, int]:

    inventory: dict[str, int] = {}

    for args in sys.argv[1:]:
        items = args.split(':')

        if len(items) != 2:
            print(f"Error - invalid parameter '{items[0]}'")
            continue

        item_name = items[0]
        item_nbr_str = items[1]
        if not item_name:
            print(f"Error - invalid parameter '{args}'")
            continue
        try:
            item_amount = int(item_nbr_str)
            if item_amount <= 0:
                raise ValueError("Quantity must be positive")
            elif item_name in inventory:
                print(f"Redundant item '{item_name}' - discarding")
            else:
                inventory[item_name] = item_amount
        except ValueError as error:
            print(f"Quantity error for '{item_name}': {error}")

    return inventory


def ft_inventory_system() -> None:

    inventory = parsing()

    if not inventory:
        print("Empty inventory: add items in format <item_name>:<quantity>")
        return

    print(f"Got inventory: {inventory}")

    print(f"Item list: {list(inventory.keys())}\n")

    total_amount = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total_amount}")

    if total_amount > 0:
        for item in inventory.keys():
            porctg = (inventory[item] / total_amount) * 100
            print(f"Item {item} represents {round(porctg, 1)}%")

        most_item = None
        least_item = None
        most_amount = float('-inf')
        least_amount = float('inf')

        for item in inventory:
            if inventory[item] > most_amount:
                most_amount = inventory[item]
                most_item = item
            if inventory[item] < least_amount:
                least_amount = inventory[item]
                least_item = item

        print(f"Item most abundant: {most_item}"
              f" with quantity {most_amount}")
        print(f"Item least abundant: {least_item}"
              f" with quantity {least_amount}")

    else:
        print("Statistics not applicable")

    print()
    inventory.update({'magic_item': 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    ft_inventory_system()
