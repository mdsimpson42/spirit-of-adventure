""" The Game World """

from source.game.inventory import Inventory
from source.game.goal import Goal
from source.entities.room import Room
from source.utilities.string_utils import print_line

class GameWorld:
    """ The Game World """

    def __init__(self):
        self.name = "No Name"
        self.filename = ""
        self.description = "No Description"
        self.player_description = None
        self.rooms = []
        self.goals = []
        self.current_room: Room = None
        self.inventory = Inventory()

    def set_text(self, name, filename, description):
        """ Set Name and Description """
        self.name = name
        self.filename = filename
        self.description = description

    def add_room(self, room):
        """ Add Room """
        self.rooms.append(room)

    def get_room(self, room_id):
        """ Get Room by ID """
        room: Room
        for room in self.rooms:
            if room.get_object_id() == room_id:
                return room

        return None

    def add_goal(self, goal):
        """ Add Goal """
        self.goals.append(goal)

    def final_setup(self):
        """ Final Setup Step once world is constructed. """
        self.current_room = self.rooms[0]

    def get_name(self):
        """ Get World Name """
        return self.name

    def get_filename(self):
        """ Get File Name """
        return self.filename

    def get_description(self):
        """ Get World Description"""
        return self.description

    def get_current_room(self):
        """ Get the Current Room """
        return self.current_room

    def get_player_description(self):
        """ Get the Player Description """
        return self.player_description

    def set_player_description(self, description):
        """ Get the Player Description """
        self.player_description = description

    def set_current_room(self, room_id):
        """ Set the Current Room """
        room: Room
        for room in self.rooms:
            if room.get_object_id() == room_id:
                self.current_room = room

    def examine_current_room(self):
        """ Examine the current room """
        print(f"\nYou are in the {self.current_room.get_name()}.\n")
        print_line(self.current_room.get_description())
        self.current_room.list_connections()
        self.current_room.list_items()
        self.current_room.list_characters()

    def inventory_size(self):
        """ How many items are in the inventory """
        return self.inventory.num_items()

    def inventory_contents(self):
        """ List Inventory Contents """
        self.inventory.list_items()

    def examine_item(self, item_name):
        """ Examine an item """
        if self.inventory.contains(item_name) is not None:
            print(self.inventory.contains(item_name).get_description())
        elif self.current_room.contains(item_name) is not None:
            print(self.current_room.contains(item_name).get_description())
        else:
            print(f"\nThere is no {item_name} in the current room or in your inventory.")

    def use_item(self, item_name):
        """ Use an item in the current room / your inventory """
        if self.inventory.contains(item_name) is not None:
            item = self.inventory.contains(item_name)
            self.current_room.use_item(item)
        else:
            print(f"You are not carrying a {item_name}.")

    def pick_up(self, item_name):
        """ Try to pick up an item """
        if self.current_room.contains(item_name):
            if self.current_room.contains(item_name).is_moveable():
                self.inventory.add_item(
                    self.current_room.remove_item(item_name))
                print(f"\nYou pick up the {item_name}.")
            else:
                print(f"\nYou cannot pick up the {item_name}.")
        else:
            print(f"\nThere is no {item_name}.")

    def drop(self, item_name):
        """ Try to drop an item """
        if self.inventory.contains(item_name):
            self.current_room.add_object(self.inventory.remove_item(item_name))
            print(f"You drop the {item_name}.")
        else:
            print(f"You are not carrying a {item_name}.")

    def list_goals(self):
        """ List all of the player's goals """
        print("\nYour goals are:")
        goal: Goal
        for goal in self.goals:
            print(f"\n{goal.get_goal_id()} - {goal.get_display_name()}")
            print(f"{goal.get_description()}")

    def check_goals(self):
        """ Check all of the goals """
        goal: Goal
        for goal in self.goals:
            if not goal.is_complete():
                if goal.get_item_id() != -1 and goal.get_room_id() != -1:
                    if (self.inventory.contains(goal.get_item_id())
                        and self.current_room.get_object_id() == goal.get_room_id()):
                        goal.set_complete()
                        if goal.ends_the_game():
                            return goal.get_result()
                elif goal.get_item_id() == -1:
                    if self.current_room.get_object_id() == goal.get_room_id():
                        goal.set_complete()
                        if goal.ends_the_game():
                            return goal.get_result()
                elif goal.get_room_id() is -1:
                    if self.inventory.contains(goal.get_item_id()):
                        goal.set_complete()
                        if goal.ends_the_game():
                            return goal.get_result()

        return "continue"

    def talk_to(self, character_name):
        """ Talk to a character """
        self.current_room.talk_to(character_name, self.inventory)
