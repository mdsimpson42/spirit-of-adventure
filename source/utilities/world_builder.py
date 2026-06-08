""" Builder of Worlds """

import json

from source.entities.item import Item
from source.game.game_world import GameWorld
from source.game.goal import Goal
from source.entities.zone import Zone
from source.entities.room import Room
from source.entities.connection import Connection
from source.entities.door import Door
from source.utilities.string_utils import get_opposite
from source.utilities.file_utils import get_resource_path


def load_world(filename: str) -> GameWorld:
    """Load and construct a game world from a JSON file.

    Args:
        filename (str): Game world JSON filename inside the games directory.

    Returns:
        GameWorld: Fully constructed game world instance.
    """

    full_filename = get_resource_path("games", filename)
    with open(full_filename, encoding="utf-8") as file:
        params = json.load(file)
        params["filename"] = filename

        new_world = GameWorld(**params)

        for zone in params["zones"]:
            new_zone = Zone(**zone)

            for location in zone["locations"]:
                new_room = Room(**location)
                new_zone.add_room(new_room)

            new_world.add_zone(new_zone)

        for connection in params["connections"]:
            room_1 = new_world.get_room(connection["room-1"])
            room_2 = new_world.get_room(connection["room-2"])

            if room_1 is None or room_2 is None:
                continue

            connection["destination"] = connection["room-2"]

            if "no_door" in connection and connection["no_door"] is True:
                new_connection = Connection(**connection)
            else:
                new_connection = Door(**connection)

            room_1.add_connection(connection["direction"], new_connection)

            connection["destination"] = connection["room-1"]
            connection["direction"] = get_opposite(connection["direction"])

            if "no_door" in connection and connection["no_door"] is True:
                new_connection = Connection(**connection)
            else:
                new_connection = Door(**connection)

            room_2.add_connection(connection["direction"], new_connection)

        for goal in params["goals"]:
            new_goal = Goal(**goal)
            new_world.add_goal(new_goal)

        if "player" in params:
            player_data = params["player"]

            if "name" in player_data:
                new_world.get_player().set_name(player_data["name"])

            if "description" in player_data:
                new_world.get_player().set_description(player_data["description"])

        if "inventory" in params:
            for item in params["inventory"]:
                new_object = Item(**item)
                new_world.get_inventory().add_item(new_object)

        new_world.final_setup()

    return new_world
