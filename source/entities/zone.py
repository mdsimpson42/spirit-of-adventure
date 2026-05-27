""" A location within the game """

from typing import Any

from source.entities.object import Object
from source.entities.room import Room


class Zone(Object):
    """ A subset of the game world, containing multiple locations/rooms """

    def __init__(self, **params: Any) -> None:
        super().__init__(**params)
        self.rooms: list[Room] = []

    def add_room(self, room: Room) -> None:
        ''' Add a room to the zone '''
        self.rooms.append(room)

    def get_rooms(self) -> list[Room]:
        """ Get rooms in the zone. """
        return self.rooms

    def set_rooms(self, rooms: list[Room]) -> None:
        """ Replace rooms in the zone. """
        self.rooms = rooms
