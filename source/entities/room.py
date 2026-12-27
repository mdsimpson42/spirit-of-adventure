""" A location within the game """

from functools import partial
from typing import Any, TypedDict

from source.entities.object import Object
from source.entities.item import Item
from source.entities.obstacle import Obstacle
from source.entities.npc import NPC
from source.entities.connection import Connection
from source.entities.door import Door
from source.entities.lockable import Lockable
from source.entities.container import Container
from source.utilities.string_utils import print_line


class RoomConnection(TypedDict):
    """ A connection leading from a room to another room """
    direction: str
    connection: Connection


class Room(Object):
    """ A room/location in the game world """

    def __init__(self, **params: Any) -> None:
        """Initialize a room from serialized world data.

        Args:
            **params (Any): Room fields including items, containers, and characters.
        """
        super().__init__(**params)
        self.items: list[Item] = []
        self.characters: list[NPC] = []
        self.connections: list[RoomConnection] = []

        for item in params.get("items", []):
            self.add_item(Item(**item), item.get("hidden-by"))

        for container in params.get("containers", []):
            self.add_item(Container(**container), container.get("hidden-by"))

        if "characters" in params:
            for character in params["characters"]:
                new_character = NPC(**character)
                self.characters.append(new_character)

    def add_connection(self, direction: str, connection: Connection) -> None:
        """Add an outgoing connection to this room.

        Args:
            direction (str): Direction keyword used to traverse the connection.
            connection (Connection): Connection object for that direction.
        """
        self.connections.append({"direction": direction, "connection": connection})

    def list_connections(self) -> None:
        """Print all outgoing room connections."""
        print("")
        for connection in self.connections:
            direction = connection["direction"]
            room_name = connection["connection"].get_display_name()
            print(f"- To the {direction} is the {room_name}.")
        print("")

    def get_connection(self, direction: str) -> Connection | None:
        """Get a connection by travel direction.

        Args:
            direction (str): Direction keyword to search.

        Returns:
            Connection | None: Matching connection or None if no match exists.
        """
        for connection in self.connections:
            if connection["direction"] == direction:
                return connection["connection"]

        return None

    def get_connection_by_name(self, name: str) -> Connection | None:
        """Get a connection by its simplified object name or an alternate name.

        Args:
            name (str): Connection object name.

        Returns:
            Connection | None: Matching connection or None.
        """
        for connection in self.connections:
            if name in connection["connection"].get_alt_names():
                return connection["connection"]

        return None

    def add_item(self, new_item: Item, hidden_by: dict[str, Any] | None = None) -> None:
        """Add an item to the room.

        Args:
            new_item (Item): Item instance to add.
            hidden_by (dict | None): Optional obstacle to place in front of the item.
        """
        if hidden_by is not None:
            new_item = Obstacle(new_item.get_display_name(), partial(self.add_item, new_item), **hidden_by)
        self.items.append(new_item)

    def contains_item(self, item_name: str) -> Item | None:
        """Find an item by name in the room or open containers.

        Args:
            item_name (str): Item name or alternate name to search for.

        Returns:
            Item | None: Matching item if found, otherwise None.
        """
        item: Item
        for item in self.items:
            if item_name in item.get_alt_names():
                return item

            if isinstance(item, Container) and item.is_open():
                contained = item.contains(item_name)
                if contained is not None:
                    return contained

        return None

    def remove_item(self, item_name: str) -> Item | None:
        """Remove an item from the room or contained containers.

        Args:
            item_name (str): Simplified item name to remove.

        Returns:
            Item | None: Removed item if found, otherwise None.
        """
        item: Item
        for item in self.items:
            if item_name in item.get_alt_names():
                self.items.remove(item)
                return item

            if isinstance(item, Container) and item.is_open():
                removed = item.remove(item_name)
                if removed is not None:
                    return removed

        return None

    def remove_character(self, character_name: str) -> NPC | None:
        """Remove a character from the room by name.

        Args:
            character_name (str): Simplified character name.

        Returns:
            NPC | None: Removed character if found, otherwise None.
        """
        character: NPC
        for character in self.characters:
            if character.get_name() == character_name:
                self.characters.remove(character)
                return character

        return None

    def list_items(self) -> None:
        """Print the items visible in the room."""
        if len(self.items) != 0:
            print("The room contains:")
            item: Object
            for item in self.items:
                if item != self.items[len(self.items)-1]:
                    print(f"- a {item.get_display_name()},")
                else:
                    print(f"- a {item.get_display_name()}.")
            print("")
        else:
            print("There are no items here.\n")

    def add_character(self, character: NPC) -> None:
        """Add a character to this room.

        Args:
            character (NPC): NPC instance to add.
        """
        self.characters.append(character)

    def list_characters(self) -> None:
        """Print all characters currently in the room."""
        if len(self.characters) != 0:
            print("In the room with you are:")
            character: NPC
            for character in self.characters:
                print(f"- {character.get_display_name()}", end="")
                if character != self.characters[len(self.characters)-1]:
                    print(",")
                else:
                    print(".")
        else:
            print("There is no-one else nearby.")

    def contains_character(self, character_name: str) -> NPC | None:
        """Find a character by name or alternate name.

        Args:
            character_name (str): Character name to search for.

        Returns:
            NPC | None: Matching character if found, otherwise None.
        """
        character: NPC
        for character in self.characters:
            if character_name in character.get_alt_names():
                return character

        return None

    def use_item(self, item: Item) -> None:
        """Attempt to use an item in this room context.

        Args:
            item (Item): Inventory item to use.
        """
        success = False

        room_connection: RoomConnection
        for room_connection in self.connections:
            success = self.unlock_door(item, room_connection["connection"])
            if success:
                break

        character: NPC
        for character in self.characters:
            if character.get_required_item() == item.get_object_id():
                character_name = character.get_display_name()
                item_name = item.get_display_name()
                if character.has_given_reward():
                    print("You use the " + item_name + " on " + character_name)
                    print("But they are no longer interested")
                else:
                    print_line(f"{character.get_reward_text(item_name)}")
                    print_line(f"{character_name}  says: \"{character.get_reward_phrase()}.")
                    print_line(f"{character_name} gives you the {character.get_reward_item().get_display_name()}.")
                success = True
                break

        if success is False:
            print("You cannot use the " + item.get_display_name() + " here.")

    def unlock_door(self, item: Item, door: Connection) -> bool:
        """Attempt to unlock a lockable connection using an item.

        Args:
            item (Item): Candidate key item.
            door (Connection): Connection to unlock.

        Returns:
            bool: True if the connection was unlocked or already unlocked.
        """

        if isinstance(door, Lockable):
            if door.get_key_id() == item.get_object_id():
                if door.is_locked():
                    door.unlock(item.get_object_id())
                    print("\nYou use the " + item.get_display_name() + " to unlock the " + door.get_display_name())
                    return True

                print("You have already unlocked the " + door.get_display_name())
                return True
        return False

    def enter_from(self, direction: str) -> None:
        """Open the door the player just used to enter this room.

        Args:
            direction (str): Opposite direction of player movement.
        """
        for connection in self.connections:
            if connection["direction"] == direction:
                door = connection["connection"]
                if isinstance(door, Door):
                    door.set_open()
                    return
