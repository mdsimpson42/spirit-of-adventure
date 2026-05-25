""" The Game World """

from source.game.inventory import Inventory
from source.game.goal import Goal
from source.entities.zone import Zone
from source.entities.room import Room
from source.game.player import Player
from source.utilities.string_utils import print_line


class GameWorld:
    """ The Game World """

    def __init__(self, name: str, filename: str, description: str) -> None:
        self.name = name
        self.filename = filename
        self.description = description
        self.zones: list[Zone] = []
        self.goals: list[Goal] = []
        self.current_zone: Zone
        self.current_room: Room
        self.player = Player()

    def add_zone(self, zone: Zone) -> None:
        """ Add Zone """
        self.zones.append(zone)

    def get_room(self, room_id: int) -> Room | None:
        """ Get Room by ID """
        zone: Zone
        for zone in self.zones:
            room: Room
            for room in zone.rooms:
                if room.get_object_id() == room_id:
                    return room

        return None

    def add_goal(self, goal: Goal) -> None:
        """ Add Goal """
        self.goals.append(goal)

    def final_setup(self) -> None:
        """ Final Setup Step once world is constructed. """
        self.current_zone = self.zones[0]
        self.current_room = self.current_zone.rooms[0]

    def get_name(self) -> str:
        """ Get World Name """
        return self.name

    def get_filename(self) -> str:
        """ Get File Name """
        return self.filename

    def get_description(self) -> str:
        """ Get World Description"""
        return self.description

    def get_current_room(self) -> Room:
        """ Get the Current Room """
        return self.current_room

    def get_player(self) -> Player:
        """ Get the Player Description """
        return self.player

    def set_name(self, name: str) -> None:
        """ Set World Name """
        self.name = name

    def set_filename(self, filename: str) -> None:
        """ Set world file name """
        self.filename = filename

    def set_description(self, description: str) -> None:
        """ Set world description """
        self.description = description

    def get_zones(self) -> list[Zone]:
        """ Get world zones. """
        return self.zones

    def set_zones(self, zones: list[Zone]) -> None:
        """ Replace world zones. """
        self.zones = zones

    def get_goals(self) -> list[Goal]:
        """ Get world goals. """
        return self.goals

    def set_goals(self, goals: list[Goal]) -> None:
        """ Replace world goals. """
        self.goals = goals

    def get_current_zone(self) -> Zone:
        """ Get current zone. """
        return self.current_zone

    def set_current_zone(self, zone: Zone) -> None:
        """ Set current zone. """
        self.current_zone = zone

    def set_current_room_obj(self, room: Room) -> None:
        """ Set current room by object reference. """
        self.current_room = room

    def set_player(self, player: Player) -> None:
        """ Set the world player object. """
        self.player = player

    def set_current_room(self, room_id: int) -> None:
        """ Set the Current Room """
        room: Room
        for room in self.current_zone.rooms:
            if room.get_object_id() == room_id:
                self.current_room = room

    def examine_current_room(self) -> None:
        """ Examine the current room """
        print(f"\nYou are in the {self.current_room.get_name()}.\n")
        print_line(self.current_room.get_description()+"\n")
        self.current_room.list_connections()
        self.current_room.list_items()
        self.current_room.list_characters()

    def get_inventory(self) -> Inventory:
        """ Get the player's inventory """
        return self.player.get_inventory()

    def examine_item(self, item_name: str) -> None:
        """ Examine an item """
        inventory_item = self.get_inventory().contains(item_name)
        room_item = self.current_room.contains_item(item_name)

        if inventory_item is not None:
            print(inventory_item.get_description())
        elif room_item is not None:
            print(room_item.get_description())
        else:
            print(f"\nThere is no {item_name} in the current room or in your inventory.")

    def use_item(self, item_name: str) -> None:
        """ Use an item in the current room / your inventory """
        if self.get_inventory().contains(item_name) is not None:
            item = self.get_inventory().contains(item_name)
            if item is not None:
                self.current_room.use_item(item)
        else:
            print(f"You are not carrying a {item_name}.")

    def pick_up(self, item_name: str) -> None:
        """ Try to pick up an item """
        item = self.current_room.contains_item(item_name)
        if item is not None:
            if item.is_moveable():
                removed_item = self.current_room.remove_item(item_name)
                if removed_item is not None:
                    self.get_inventory().add_item(removed_item)
                print(f"\nYou pick up the {item_name}.")
            else:
                print(f"\nYou cannot pick up the {item_name}.")
        else:
            print(f"\nThere is no {item_name}.")

    def drop(self, item_name: str) -> None:
        """ Try to drop an item """
        item = self.get_inventory().contains(item_name)
        if item is not None:
            self.current_room.add_item(item)
            self.get_inventory().remove_item(item_name)
            print(f"You drop the {item_name}.")
        else:
            print(f"You are not carrying a {item_name}.")

    def list_goals(self) -> None:
        """ List all of the player's goals """
        print("\nYour goals are:")
        goal: Goal
        for goal in self.goals:
            print(f"\n{goal.get_goal_id()} - {goal.get_display_name()}")
            print(f"{goal.get_description()}")

    def check_goals(self) -> str:
        """ Check all of the goals """
        goal: Goal
        for goal in self.goals:
            if not goal.is_complete():
                if goal.get_item_id() != -1 and goal.get_room_id() != -1:
                    if (
                        self.get_inventory().contains(goal.get_item_id())
                        and self.current_room.get_object_id() == goal.get_room_id()
                    ):
                        goal.set_complete()
                        if goal.ends_the_game():
                            return goal.get_result()
                elif goal.get_item_id() == -1:
                    if self.current_room.get_object_id() == goal.get_room_id():
                        goal.set_complete()
                        if goal.ends_the_game():
                            return goal.get_result()
                elif goal.get_room_id() == -1:
                    if self.get_inventory().contains(goal.get_item_id()):
                        goal.set_complete()
                        if goal.ends_the_game():
                            return goal.get_result()

        return "continue"
