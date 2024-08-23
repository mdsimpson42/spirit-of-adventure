""" A location within the game """

from source.entities.object import Object
from source.entities.item import Item
from source.entities.npc import NPC
from source.entities.connection import Connection
from source.entities.door import Door
from source.entities.container import Container

class Room(Object):
    """ A room/location in the game world """

    def __init__(self, **params):
        super().__init__(**params)
        self.items = []
        self.characters = []
        self.connections  = []

        if "items" in params:
            for item in params["items"]:
                item = Item(**item)
                self.items.append(item)

        if "containers" in params:
            for container in params["containers"]:
                new_container = Container(**container)
                self.items.append(new_container)

        if "characters" in params:
            for character in params["characters"]:
                new_character = NPC(**character)
                self.characters.append(new_character)

    def add_connection(self, direction: str, connection: Connection):
        """ Add Connection """
        self.connections.append({ "direction": direction, "connection": connection })

    def list_connections(self):
        """ List all connections leading from the room """
        print("")
        for connection in self.connections:
            direction = connection["direction"]
            room_name = connection["connection"].get_display_name()
            print (f"- To the {direction} is the {room_name}.")
        print("")

    def get_connection(self, direction):
        """ Get connection  """
        for connection in self.connections:
            if connection["direction"] == direction:
                return connection["connection"]

        return None

    def get_connection_by_name(self, name):
        """ Get connection  """
        for connection in self.connections:
            if connection["connection"].get_name() == name:
                return connection["connection"]

        return None

    def add_item(self, new_item: Item):
        """ Add an Item to the room """
        self.items.append(new_item)

    def contains_item(self, item_name):
        """ Check if the room contains an item """
        item: Item
        for item in self.items:
            if item_name in item.get_alt_names():
                return item

            if isinstance(item, Container) and item.is_open():
                return item.contains(item_name)

        return None

    def remove_item(self, item_name):
        """ Remove an item from the room """
        item: Item
        for item in self.items:
            if item.get_name() == item_name:
                self.items.remove(item)
                return item

            if isinstance(item, Container):
                return item.remove(item_name)

        return None

    def remove_character(self, character_name):
        """ Remove a character from the room """
        character: NPC
        for character in self.characters:
            if character.get_name() == character_name:
                self.characters.remove(character)
                return character

        return None

    def list_items(self):
        """ List the items in the room """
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

    def add_character(self, character):
        """ Add character to the room """
        self.characters.append(character)

    def list_characters(self):
        """ List the characters in the room """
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

    def contains_character(self, character_name):
        """ Check if the room contains an item """
        character: NPC
        for character in self.characters:
            if character_name in character.get_alt_names():
                return character

        return None

    def use_item(self, item: Item):
        """ Attempt to use the specified item """
        success = False

        connection: Connection
        for connection in self.connections:
            success = self.unlock_door(item, connection[1])
            if success:
                break

        character: NPC
        for character in self.characters:
            if character.get_required_item() == item.get_object_id():
                character_name = character.get_display_name()
                if character.has_given_reward():
                    print("You use the " + item + " on " + character_name)
                    print("But they are no longer interested")
                else:
                    print("You use the " + item + " on " + character_name)
                    print(f"{character_name}  says: \"{character.get_reward_phrase()}.")
                    print(f"{character_name} gives you the { character.get_reward_item().get_display_name()}.")
                success = True
                break

        if success is False:
            print("You cannot use the " + item.get_display_name() + " here.")

    def unlock_door(self, item: Item, door: Connection):
        """ Attempt to unlock the door with an item """
        if door.get_key_id() == item.get_object_id():
            if door.is_locked():
                door.unlock()
                print("\nYou use the " + item.get_display_name() + " to unlock the " + door.get_display_name())
                return True

            print("You have already unlocked the " + door.get_display_name())
            return True
        return False

    def enter_from(self, direction):
        """ Open the door that the player just entered through"""
        for connection in self.connections:
            if connection["direction"] == direction:
                door = connection["connection"]
                if isinstance(door, Door):
                    door.set_open()
                    return
