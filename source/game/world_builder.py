""" Builder of Worlds """

import json

from source.game.game_world import GameWorld
from source.game.goal import Goal
from source.entities.room import Room
from source.entities.connection import Connection
from source.entities.door import Door
from source.entities.item import Item
from source.entities.container import Container
from source.entities.npc import NPC

from source.utilities.string_utils import get_opposite

class WorldBuilder:
    """ Code to build a world from the JSON file """

    def __init__(self) -> None:
        pass

    def load_world(self, filename):
        """ Load World from filename"""

        full_filename = "games/"+filename
        with open(full_filename, encoding="utf-8") as file:
            data = json.load(file)

            world_name = data["title"]
            world_description = data["description"]

            new_world = GameWorld()

            for location in data["locations"]:
                new_room = Room(**location)

                if "items" in location:
                    for item in location["items"]:
                        item = Item(**item)
                        new_room.add_item(item)

                if "containers" in location:
                    for container in location["containers"]:
                        new_container = Container(**container)

                        for item in container["items"]:
                            item = Item(**item)
                            new_container.add_item(item)

                        new_room.add_item(new_container)

                if "characters" in location:
                    for character in location["characters"]:
                        new_character = NPC(**character)

                        if "reward" in character:
                            item = Item(**character["reward"])
                            new_character.add_reward(item)

                        new_room.add_character(new_character)

                new_world.add_room(new_room)

            for connection in data["connections"]:
                room_1 = new_world.get_room(connection["room_1"])
                room_2 = new_world.get_room(connection["room_2"])

                connection["destination"] = connection["room_2"]

                if "no_door" in connection and connection["no_door"] is True:
                    new_connection = Connection(**connection)
                else:
                    new_connection = Door(**connection)

                room_1.add_connection(connection["direction"], new_connection)

                connection["destination"] = connection["room_1"]
                connection["direction"] = get_opposite(connection["direction"])

                if "no_door" in connection and connection["no_door"] is True:
                    new_connection = Connection(**connection)
                else:
                    new_connection = Door(**connection)

                room_2.add_connection(connection["direction"], new_connection)

            for goal in data["goals"]:
                new_goal = Goal(**goal)
                new_world.add_goal(new_goal)

            new_world.set_text(world_name, filename, world_description)
            new_world.final_setup()

        return new_world
