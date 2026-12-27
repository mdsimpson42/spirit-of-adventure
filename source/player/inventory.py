""" The Player's Inventory, containing all their picked up Items """

from source.entities.item import Item


class Inventory:
    """ The Player's Inventory """

    def __init__(self) -> None:
        """Initialize an empty inventory."""
        self.items: list[Item] = []

    def add_item(self, item: Item) -> None:
        """Add an item to inventory.

        Args:
              item (Item): Item to add.
        """
        self.items.append(item)

    def list_items(self) -> None:
        """Print all currently held inventory items."""

        if len(self.items) > 0:
            print("\nYour inventory contains:")

            item: Item
            for item in self.items:
                print(f"- a {item.get_name()}", end="")
                if item != self.items[len(self.items)-1]:
                    print(",")
                else:
                    print(".")
        else:
            print("\nYour inventory is empty.")

    def num_items(self) -> int:
        """Count the number of items in inventory.

        Returns:
            int: Number of stored items.
        """
        return len(self.items)

    def contains(self, search_object: str | int) -> Item | None:
        """Find an item by name, alternate name or object ID.

        Args:
            search_object (str | int): Item name (str) or object ID (int).

        Returns:
            Item | None: Matching item if found, otherwise None.
        """
        item: Item
        for item in self.items:
            if isinstance(search_object, str):
                if item.get_name() == search_object:
                    return item
            elif isinstance(search_object, int):
                if item.get_object_id() == search_object:
                    return item

        # An exact primary name takes precedence over another item's alias.
        if isinstance(search_object, str):
            for item in self.items:
                if search_object in item.get_alt_names():
                    return item

        return None

    def remove_item(self, item_name: str) -> Item | None:
        """Remove an item from inventory by primary or alternate name.

        Args:
            item_name (str): Simplified item name.

        Returns:
            Item | None: Removed item if found, otherwise None.
        """
        item = self.contains(item_name)
        if item is not None:
            self.items.remove(item)
        return item

    def get_items(self) -> list[Item]:
        """Get all items currently in inventory.

        Returns:
            list[Item]: Stored items.
        """
        return self.items

    def set_items(self, items: list[Item]) -> None:
        """Replace inventory contents.

        Args:
              items (list[Item]): New list of items to store.
        """
        self.items = items
