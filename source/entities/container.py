""" A Container is an Item that may contain other Items """

from typing import Any

from source.entities.item import Item
from source.entities.lockable import Lockable


class Container(Item, Lockable):
    """ A Container that holds Items """

    def __init__(self, **params: Any) -> None:
        Item.__init__(self, **params)
        Lockable.__init__(self, **params)

        self.contents = []

        for item in params["items"]:
            item = Item(**item)
            self.contents.append(item)

    def list_contents(self) -> None:
        """ List the contents of the Container """
        if len(self.contents) != 0:
            print("The " + self.get_name() + " contains:")
            for item in self.contents:
                print("- " + item.get_name())
        else:
            print("The " + self.get_name() + " is empty.")

    def contains(self, item_name: str) -> Item | None:
        """ Check if the container holds an item """
        item: Item
        for item in self.contents:
            if item.get_name() == item_name:
                return item

        return None

    def remove(self, item_name: str) -> Item | None:
        """ Remove Item from the Container """
        item: Item
        for item in self.contents:
            if item.get_name() == item_name:
                self.contents.remove(item)
                return item

        return None

    def remove_contents(self) -> list[Item]:
        """ Get the Items from the Container """
        rewards = self.contents
        self.contents = []
        return rewards

    def get_contents(self) -> list[Item]:
        """ Get current contents. """
        return self.contents

    def set_contents(self, contents: list[Item]) -> None:
        """ Replace container contents. """
        self.contents = contents
