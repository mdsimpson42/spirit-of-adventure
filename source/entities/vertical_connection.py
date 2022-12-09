""" A class to represnet a vertical connection - a hatch, a ladder or a rope """

from source.entities.connection import Connection

class VerticalConnection(Connection):
    """ A vertical connection (up/down) """
    def __init__(self, **params):
        super().__init__(**params)

        self.direction = ""
