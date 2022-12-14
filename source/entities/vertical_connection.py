""" A class to represent a vertical connection - a hatch, ladder or rope """

from source.entities.connection import Connection

class VerticalConnection(Connection):
    """ A vertical connection (up/down) """

    def __init__(self, **params):
        super().__init__(**params)
        self.direction = ""
