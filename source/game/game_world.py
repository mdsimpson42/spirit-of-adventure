""" The Game World """

from source.player.inventory import Inventory
from source.game.goal import Goal
from source.entities.zone import Zone
from source.entities.room import Room
from source.player.player import Player
from source.utilities.string_utils import print_line


class GameWorld:
    """ The Game World """

    def __init__(
        self,
        **params,
    ) -> None:
        """Initialize game world state.

        Args:
            name (str): Display title of the game world.
            filename (str): Source world filename.
            description (str): Narrative world description.
            genre (str): The genre of the game.
            opening_text (str | None): Optional opening text template.
        """
        self.name: str = params["title"]
        self.filename: str = params["filename"]
        self.description: str = params["description"]
        self.genre: str = params["genre"]
        self.author: str = params["author"]
        self.author_tag: str | None = params.get("author-tag", None)
        self.zones: list[Zone] = []
        self.goals: list[Goal] = []
        self.current_zone: Zone
        self.current_room: Room
        self.player = Player()

        self.opening_text: str = params["opening-text"] if "opening-text" in params else ""
        self.version: str | None = params["version"] if "version" in params else None

    def add_zone(self, zone: Zone) -> None:
        """Add a zone to the world.

        Args:
            zone (Zone): Zone to append.
        """
        self.zones.append(zone)

    def get_room(self, room_id: int) -> Room | None:
        """Get a room by object ID across all zones.

        Args:
            room_id (int): Room object ID.

        Returns:
            Room | None: Matching room or None if not found.
        """
        zone: Zone
        for zone in self.zones:
            room: Room
            for room in zone.rooms:
                if room.get_object_id() == room_id:
                    return room

        return None

    def add_goal(self, goal: Goal) -> None:
        """Add a goal to the world.

        Args:
            goal (Goal): Goal to append.
        """
        self.goals.append(goal)

    def final_setup(self) -> None:
        """ Perform final world initialization after loading. """
        self.current_zone = self.zones[0]
        self.current_room = self.current_zone.rooms[0]

        if self.opening_text == "":
            self.opening_text = f"You find yourself in the {self.current_room.get_name()}."

    def get_name(self) -> str:
        """Get world name.

        Returns:
            str: World title.
        """
        return self.name

    def get_filename(self) -> str:
        """Get source filename for this world.

        Returns:
            str: World filename.
        """
        return self.filename

    def get_description(self) -> str:
        """Get world description text.

        Returns:
            str: Narrative description.
        """
        return self.description

    def get_opening_text(self) -> str:
        """Get resolved opening text for the current room.

        Returns:
            str: Opening text with room name substituted.
        """

        return self.opening_text

    def get_current_room(self) -> Room:
        """Get the currently active room.

        Returns:
            Room: Current room object.
        """
        return self.current_room

    def get_player(self) -> Player:
        """Get the player object.

        Returns:
            Player: Player instance for this world.
        """
        return self.player

    def set_name(self, name: str) -> None:
        """Set world name.

        Args:
            name (str): New world title.
        """
        self.name = name

    def set_filename(self, filename: str) -> None:
        """Set source filename for this world.

        Args:
            filename (str): World filename.
        """
        self.filename = filename

    def set_description(self, description: str) -> None:
        """Set world description text.

        Args:
            description (str): New narrative description.
        """
        self.description = description

    def get_author(self) -> str:
        """Get the author of the game.

        Returns:
            str: The game author.
        """
        return self.author

    def get_author_tag(self) -> str | None:
        """Get the author's social media tag.

        Returns:
            str | None: The author's social media tag, or None if not specified.
        """
        return self.author_tag

    def get_genre(self) -> str:
        """Get the genre of the game.

        Returns:
            str: The game genre.
        """
        return self.genre

    def set_opening_text(self, opening_text: str) -> None:
        """Set opening text template.

        Args:
            opening_text (str): Opening text template.
        """
        self.opening_text = opening_text

    def get_zones(self) -> list[Zone]:
        """Get all zones in the world.

        Returns:
            list[Zone]: Loaded zones.
        """
        return self.zones

    def set_zones(self, zones: list[Zone]) -> None:
        """Replace all zones in the world.

        Args:
            zones (list[Zone]): New zone list.
        """
        self.zones = zones

    def get_goals(self) -> list[Goal]:
        """Get all goals in the world.

        Returns:
            list[Goal]: Goal definitions.
        """
        return self.goals

    def set_goals(self, goals: list[Goal]) -> None:
        """Replace world goals.

        Args:
            goals (list[Goal]): New list of goals.
        """
        self.goals = goals

    def get_current_zone(self) -> Zone:
        """Get current active zone.

        Returns:
            Zone: Current zone.
        """
        return self.current_zone

    def set_current_zone(self, zone: Zone) -> None:
        """Set current active zone.

        Args:
            zone (Zone): Zone to activate.
        """
        self.current_zone = zone

    def set_current_room_obj(self, room: Room) -> None:
        """Set current room by object reference.

        Args:
            room (Room): Room object to activate.
        """
        self.current_room = room

    def set_player(self, player: Player) -> None:
        """Set the world player object.

        Args:
            player (Player): Player instance.
        """
        self.player = player

    def set_current_room(self, room_id: int) -> None:
        """Set current room by ID within the current zone.

        Args:
            room_id (int): Room object ID.
        """
        room: Room
        for room in self.current_zone.rooms:
            if room.get_object_id() == room_id:
                self.current_room = room

    def examine_current_room(self) -> None:
        """ Print details about the current room. """
        print(f"\nYou are in the {self.current_room.get_name()}.\n")
        print_line(self.current_room.get_description()+"\n")
        self.current_room.list_connections()
        self.current_room.list_items()
        self.current_room.list_characters()

    def get_inventory(self) -> Inventory:
        """Get the player's inventory.

        Returns:
            Inventory: Player inventory object.
        """
        return self.player.get_inventory()

    def examine_item(self, item_name: str) -> None:
        """Print details about an item in room or inventory.

        Args:
            item_name (str): Item name to inspect.
        """
        inventory_item = self.get_inventory().contains(item_name)
        room_item = self.current_room.contains_item(item_name)

        if inventory_item is not None:
            print(inventory_item.get_description())
        elif room_item is not None:
            print(room_item.get_description())
        else:
            print(f"\nThere is no {item_name} in the current room or in your inventory.")

    def use_item(self, item_name: str) -> None:
        """Attempt to use an inventory item in the current room.

        Args:
            item_name (str): Item name to use.
        """
        if self.get_inventory().contains(item_name) is not None:
            item = self.get_inventory().contains(item_name)
            if item is not None:
                self.current_room.use_item(item)
        else:
            print(f"You are not carrying a {item_name}.")

    def pick_up(self, item_name: str) -> None:
        """Attempt to pick up an item from the current room.

        Args:
            item_name (str): Item name to pick up.
        """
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
        """Attempt to drop an inventory item into the current room.

        Args:
            item_name (str): Item name to drop.
        """
        item = self.get_inventory().contains(item_name)
        if item is not None:
            self.current_room.add_item(item)
            self.get_inventory().remove_item(item_name)
            print(f"You drop the {item_name}.")
        else:
            print(f"You are not carrying a {item_name}.")

    def list_goals(self) -> None:
        """ Print all world goals and their descriptions. """
        print("\nYour goals are:")
        goal: Goal
        for goal in self.goals:
            goal_status = "Complete" if goal.is_complete() else "Incomplete"

            print(f"\n{goal.get_goal_id()} - {goal.get_display_name()} ({goal_status})")
            print(f"{goal.get_description()}")

    def check_goals(self) -> str:
        """Evaluate goals and return the current game status.

        Returns:
            str: continue, win, or fail based on completed goals.
        """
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

    def get_version(self) -> str | None:
        """Get the version of the game world, if specified.

        Returns:
            str | None: The game world version, or None if not specified.
        """
        return self.version