""" A Connection between two Rooms. """

from typing import Any

from source.entities.object import Object


class Connection(Object):
    """ A Connection Between Two Rooms (i.e. a Door). """

    def __init__(self, **params: Any) -> None:
        super().__init__(**params)

        self.destination = params["destination"]
        self.direction = params["direction"]

    def get_destination(self) -> int:
        """ Get the id of the Room that the connection leads to. """
        return self.destination

    def get_direction(self) -> str:
        """ Get the direction that the connection heads in. """
        return self.direction

    def set_destination(self, destination: int) -> None:
        """ Set destination room id. """
        self.destination = destination

    def set_direction(self, direction: str) -> None:
        """ Set connection direction. """
        self.direction = direction
