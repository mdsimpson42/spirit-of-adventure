""" Builder of Worlds """

import json

from source.game.game_world import GameWorld
from source.entities.room import Room
from source.entities.connection import Connection
from source.entities.item import Item

from source.utilities.string_utils import get_opposite

class WorldBuilder:
    """ Code to build a world from the JSON file """

    def __init__(self) -> None:
        pass

    def load_world(self, filename):
        """ Load World from filename"""

        filename = "games/"+filename
        with open(filename, encoding="utf-8") as file:
            data = json.load(file)

            world_name = data["title"]
            world_description = data["description"]

            params = { "name" : world_name }
            new_world = GameWorld(**params)

            for location in data["locations"]:
                new_room = Room(**location)

                if "items" in location:
                    for item in location["items"]:
                        item = Item(**item)
                        new_room.add_item(item)

                new_world.add_room(new_room)

            for connection in data["connections"]:
                room_1 = new_world.get_room(connection["room_1"])
                room_2 = new_world.get_room(connection["room_2"])

                params = {
                    "id": connection["id"],
                    "name": connection["name"],
                    "description": connection["description"],
                    "destination": connection["room_2"]
                }
                room_1.add_connection(connection["direction"], Connection(**params))

                params["destination"] = connection["room_1"]
                direction = get_opposite(connection["direction"])
                room_2.add_connection(direction, Connection(**params))

            new_world.set_text(world_name, world_description)
            new_world.final_setup()

        return new_world
