""" A Connection between two Rooms. """

from source.entities.object import Object

class Connection(Object):
    """ A Connection Between Two Rooms (i.e. a Door). """

    def __init__(self, **params):
        super().__init__(**params)

        self.destination = params["destination"]
        self.direction = params["direction"]

    def get_destination(self):
        """ Get the Room that the connection leads to. """
        return self.destination

    def get_direction(self):
        """ Get the direction that the connection heads in. """
        return self.direction
