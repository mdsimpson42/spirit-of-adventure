""" The Player's Inventory, containing all their picked up Items """

from source.entities.item import Item

class Inventory:
    """ The Player's Inventory """

    def __init__(self):
        self.items = []

    def add_item(self, item):
        """ Add Item to Inventory """
        self.items.append(item)

    def list_items(self):
        """ List all items in the Inventory """

        if len(self.items) > 0:
            print("\nYour inventory contains:")

            item : Item
            for item in self.items:
                print(f"- a {item.get_name()}", end="")
                if item != self.items[len(self.items)-1]:
                    print(",")
                else:
                    print(".")
        else:
            print("\nYour inventory is empty.")

    def num_items(self):
        """ The number of items in the Inventory """
        return len(self.items)

    def contains(self, search_object):
        """ Check if the Inventory contains an Item """
        if isinstance(search_object, str):
            item : Item
            for item in self.items:
                if item.get_name() == search_object:
                    return item
        elif isinstance(search_object, int):
            item : Item
            for item in self.items:
                if item.get_object_id() == search_object:
                    return item

        return None

    def remove_item(self, item_name):
        """ Remove an item from the inventory """
        item: Item
        for item in self.items:
            if item.get_name() == item_name:
                self.items.remove(item)
                return item

        return None
