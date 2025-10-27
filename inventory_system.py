"""Inventory Management System."""

import json
from datetime import datetime
from typing import Dict, List, Optional

stock_data: Dict[str, int] = {}#


def add_item(item: str = "default", qty: int = 0, logs: Optional[List[str]] = None) -> None:
    """Add a quantity of an item to the inventory."""
    if logs is None:
        logs = []#
    if not isinstance(item, str) or not isinstance(qty, int):
        raise TypeError("item must be a string and qty must be an integer.")
    if not item:
        return
    stock_data[item] = stock_data.get(item, 0) + qty
    logs.append(f"{datetime.now()}: Added {qty} of {item}")


def remove_item(item: str, qty: int) -> None:
    """Remove a quantity of an item from the inventory."""
    if not isinstance(item, str) or not isinstance(qty, int):
        raise TypeError("item must be a string and qty must be an integer.")
    try:
        stock_data[item] -= qty
        if stock_data[item] <= 0:
            del stock_data[item]
    except KeyError:#
        pass


def get_qty(item: str) -> int:
    """Return the quantity of an item (0 if not present)."""
    if not isinstance(item, str):
        raise TypeError("item must be a string.")
    return stock_data.get(item, 0)


def load_data(file: str = "inventory.json") -> None:
    """Load inventory data from a JSON file."""
    global stock_data
    try:
        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict):
            raise ValueError("Inventory file must contain a JSON object.")
        stock_data = {str(k): int(v) for k, v in data.items()}
    except FileNotFoundError:
        stock_data = {}
    except (json.JSONDecodeError, ValueError):
        raise


def save_data(file: str = "inventory.json") -> None:
    """Save inventory data to a JSON file."""
    with open(file, "w", encoding="utf-8") as f:
        json.dump(stock_data, f, indent=4)


def print_data() -> None:
    """Print a report of current inventory."""
    print("Items Report")
    for item, qty in stock_data.items():
        print(f"{item} -> {qty}")


def check_low_items(threshold: int = 5) -> List[str]:#
    """Return a list of items with quantity below the threshold."""
    if not isinstance(threshold, int):
        raise TypeError("threshold must be an integer.")
    return [item for item, qty in stock_data.items() if qty < threshold]


def main() -> None:
    """Demo usage of the inventory utilities."""
    add_item("apple", 10)
    add_item("banana", -2)
    try:
        add_item(123, "ten")
    except TypeError:
        pass
    remove_item("apple", 3)
    remove_item("orange", 1)
    print("Apple stock:", get_qty("apple"))
    print("Low items:", check_low_items())
    save_data()
    load_data()
    print_data()
#

if __name__ == "__main__":
    main()
