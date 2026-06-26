""" A Container is an Item that may contain other Items """

from typing import Any

from source.entities.item import Item
from source.entities.lockable import Lockable


class Container(Item, Lockable):
    """ A Container that holds Items (e.g a Box or Chest) """

    def __init__(self, **params: Any) -> None:
        """Initialize a container and its initial contents.

        Args:
            **params (Any): Container fields including a list of contained Items.
        """
        Item.__init__(self, **params)
        Lockable.__init__(self, **params)

        self.contents: list[Item] = []

        for item in params["items"]:
            item = Item(**item)
            self.contents.append(item)

    def list_contents(self) -> None:
        """ Print the contents of the container. """
        if len(self.contents) != 0:
            print("\nThe " + self.get_name() + " contains:")
            for item in self.contents:
                print("- " + item.get_name())
        else:
            print("\nThe " + self.get_name() + " is empty.")

    def contains(self, item_name: str) -> Item | None:
        """Find an item by name in the container.

        Args:
            item_name (str): Name to search for.

        Returns:
            Item | None: Matching item, or None if not found.
        """
        item: Item
        for item in self.contents:
            if item.get_name() == item_name:
                return item

        return None

    def remove(self, item_name: str) -> Item | None:
        """Remove the named an item from the container by name.

        Args:
            item_name (str): Name of the item to remove.

        Returns:
            Item | None: Removed item, or None if not found.
        """
        item: Item
        for item in self.contents:
            if item.get_name() == item_name:
                self.contents.remove(item)
                return item

        return None

    def remove_contents(self) -> list[Item]:
        """Remove and return every item in the container.

        Returns:
            list[Item]: All the items that were in the container.
        """
        rewards = self.contents
        self.contents = []
        return rewards

    def get_contents(self) -> list[Item]:
        """Get the current container contents.

        Returns:
            list[Item]: All the items currently inside the container.
        """
        return self.contents

    def set_contents(self, contents: list[Item]) -> None:
        """Replace the container's contents.

        Args:
            contents (list[Item]): New list of contained items.
        """
        self.contents = contents

    def add_item(self, new_item: Item) -> None:
        """Add an item to the container.

        Args:
            new_item (Item): Item to add to the container.
        """
        self.contents.append(new_item)
