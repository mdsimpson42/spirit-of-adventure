""" A location within the game """

from typing import Any

from source.entities.object import Object
from source.entities.room import Room


class Zone(Object):
    """ A subset of the game world, containing multiple locations/rooms """

    def __init__(self, **params: Any) -> None:
        """Initialize a world zone.

        Args:
            **params (Any): Serialized zone properties.
        """
        super().__init__(**params)
        self.rooms: list[Room] = []

    def add_room(self, room: Room) -> None:
        """Add a room to the zone.

        Args:
            room (Room): Room instance to append.
        """
        self.rooms.append(room)

    def get_rooms(self) -> list[Room]:
        """Get all rooms contained in this zone.

        Returns:
            list[Room]: All Rooms in the zone.
        """
        return self.rooms

    def set_rooms(self, rooms: list[Room]) -> None:
        """Replace the zone's room list.

        Args:
            rooms (list[Room]): New ordered room collection.
        """
        self.rooms = rooms
