""" A location within the game """

from source.entities.object import Object
from source.entities.item import Item
from source.entities.npc import NPC
from source.entities.connection import Connection
from source.entities.door import Door
from source.entities.container import Container

from source.game.inventory import Inventory

class Room(Object):
    """ A room/location in the game world """

    def __init__(self, **params):
        super().__init__(**params)
        self.items = []
        self.characters = []
        self.connections  = []

    def add_connection(self, direction: str, connection: Connection):
        """ Add Connection """
        self.connections.append({ "direction": direction, "connection": connection })

    def list_connections(self):
        """ List all connections leading from the room """
        print("")
        for connection in self.connections:
            direction = connection["direction"]
            room_name = connection["connection"].get_display_name()
            print ("- To the " + direction + " is the " + room_name)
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
            if item.get_name() == item_name:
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

    def list_items(self):
        """ List the items in the room """
        if len(self.items) != 0:
            print("The room contains:")
            for item in self.items:
                print("- " + item.get_display_name())
            print("")
        else:
            print("There are no items here")

    def add_character(self, character):
        """ Add character to the room """
        self.characters.append(character)

    def list_characters(self):
        """ List the characters in the room """
        if len(self.characters) != 0:
            print("In the room with you are:")
            for character in self.characters:
                print("- " + character.get_display_name())
        else:
            print("There is no-one else nearby")

    def contains_character(self, character_name):
        """ Check if the room contains an item """
        character: NPC
        for character in self.characters:
            if character.get_name() == character_name:
                return character

        return None

    def talk_to(self, character_name, inventory: Inventory):
        """ Talk to a character in the room """
        if len(self.characters) == 0:
            print("There is no one to talk to")
        else:
            character : NPC
            for character in self.characters:
                if character_name == character.get_name() or ("the " + character_name) == character.get_name():
                    if character.has_reward_item():
                        if character.has_given_reward():
                            print(character.get_phrase_three())
                        elif character.get_required_item() != 0:
                            if inventory.contains(character.get_required_item()):
                                item_name = character.get_required_item()
                                print(character_name + " notices that you have the " + item_name)
                                print(" and says: " + character.get_phrase_two)
                                print(" and gives you the " + character.get_reward_item().get_display_name())
                            else:
                                print("You don't have the required item yet")
                    else:
                        print(character_name + " says: " + character.get_phrase_one())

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
                if character.has_given_reward():
                    print("You use the " + item + " on " + character.get_display_name())
                    print("But they are no longer interested")
                else:
                    print("You use the " + item + " on " + character.get_display_name())
                    print(character.get_display_name() +
                          " says: \"" + character.get_phrase_two())
                    print(character.get_display_name() +
                          " gives you the " + character.get_reward_item.get_display_name())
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
