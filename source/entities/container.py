""" Hello world """

from source.entities.item import Item
from source.entities.lockable import Lockable

class Container(Item, Lockable):
    """ Hello world """
    def __init__(self, **params):
        """ Hello world """
        Item.__init__(self, **params)
        Lockable.__init__(self, **params)

        self.contents = []

    def add_item(self, item: Item):
        """ Hello world """
        self.contents.append(item)

    def list_contents(self):
        """ Hello world """
        if len(self.contents) != 0:
            print("The " + self.name + " contains:")
            for item in self.contents:
                print(item)
        else:
            print("The " + self.name + " is empty.")

    def get_rewards(self):
        """ Hello world """
        rewards = self.contents
        self.contents = []
        return rewards
