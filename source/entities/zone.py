""" A location within the game """

from source.entities.object import Object
from source.entities.room import Room

class Zone(Object):
    """ A subset of the game world, containing multiple locations/rooms """

    def __init__(self, **params):
        super().__init__(**params)
        self.rooms = []

    def add_room(self, room: Room):
        ''' Add a room to the zone '''
        self.rooms.append(room)
