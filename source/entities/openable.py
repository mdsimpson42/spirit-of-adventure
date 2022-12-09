""" A class to represent an item that the player can interact with """

from source.entities.object import Object

class Openable(Object):
    """ A class to represent an item that the player can interact with """
    def __init__(self, **params):
        Object.__init__(self, **params)

        self.open = ["open"]

    def is_open(self):
        """ A class to represent an item that the player can interact with """
        return self.open

    def set_open(self):
        """ A class to represent an item that the player can interact with """
        self.open = True
