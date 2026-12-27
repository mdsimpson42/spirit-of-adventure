""" The Game Engine """

import json
from os import listdir
import random

from source.game.game_world import GameWorld
from source.entities.connection import Connection
from source.entities.room import RoomConnection
from source.entities.container import Container
from source.entities.door import Door
from source.entities.npc import NPC
from source.entities.item import Item
from source.entities.obstacle import Obstacle
from source.entities.lockable import Lockable
from source.game.commands import Commands, parse_command, load_commands
from source.utilities.world_builder import load_world
from source.utilities.string_utils import (
    print_ascii_art, print_centered, print_error, print_hint, print_input, print_link,
    string_to_int, get_opposite, print_line, print_chars
)
from source.utilities.file_utils import load_file, print_file, get_resource_path

GAMES_PATH = get_resource_path("games")


class GameEngine:
    """ The Game Engine """
    def __init__(self) -> None:
        """Initialize the game engine."""
        self.game_world: GameWorld
        self.running: bool = True
        self.quit: bool = False
        self.hints: list[str] = load_file("hints.txt")
        self.title_font: str = "slant"

    def look_around(self) -> None:
        """Examine and print details of the current room."""
        self.game_world.examine_current_room()

    def move_object(self, name: str) -> None:
        """Try to move an obstacle in the current room out of the way."""
        item = self.game_world.get_current_room().contains_item(name)
        if isinstance(item, Obstacle):
            item.move_aside()
        elif item is not None:
            print(f"\nYou cannot move the {name} aside.")
        else:
            print(f"\nThere is no {name} nearby.")

    def confirm_quit(self) -> None:
        """ Prompt the player to confirm quitting. """
        print("\nAre you sure you want to exit? (\"yes\" to confirm)\n")
        print_input("::> ", end="")
        response = input()
        if response in ("yes", "y"):
            self.quit = True
            print("")
            return
        print("\nResuming game.")

    def confirm_new_game(self) -> None:
        """ Prompt the player to confirm loading a new game. """
        print("\nAre you sure you want to play a new game? (\"yes\" to confirm)\n")
        print_input("::> ", end="")
        response = input()
        if response in ("yes", "y"):
            print("\nExiting current game...\n")
            self.load_world()
        else:
            print("\nResuming game.")

    def confirm_restart(self) -> None:
        """ Prompt the player to confirm restarting the current game. """
        print("\nAre you sure you want to restart the game? (\"yes\" to confirm)\n")
        print_input("::> ", end="")
        response = input()
        if response in ("yes", "y"):
            print("\nRestarting current game...")
            filename = self.game_world.get_filename()
            self.load_world_from_file(filename)
        else:
            print("\nResuming game.")

    def add_hints(self, hints: list[str]) -> None:
        """Add hints to the game engine.

        Args:
            hints (list[str]): List of hint strings to add.
        """
        self.hints.extend(hints)

    def set_title_font(self, font: str) -> None:
        """Set the font for the game title.

        Args:
            font (str): Font name to set for the title.
        """
        self.title_font = font

    def use_key(self, key: Item, lockable: Lockable) -> bool:
        """Attempt to use an item as a key on a lockable object.

        Args:
            key (Item): Inventory item to use as a key.
            lockable (Lockable): Lockable object to unlock.

        Returns:
            bool: True if unlock succeeded, otherwise False.
        """
        if key.get_object_id() == lockable.get_key_id():

            key_id = lockable.get_key_id()
            if key_id is not None:
                lockable.unlock(key_id)

            if key.get_use_text():
                print_line(f"\n{key.get_use_text()}\n\n")
            else:
                print(f"\nYou use the {key.get_display_name()} to open {lockable.get_display_name()}")

            if key.is_destroyed_on_use():
                print(f"The {key.get_display_name()} is destroyed in the process.")
                self.game_world.get_inventory().remove_item(key.get_name())

            return True
        return False

    def unlock(self, lockable: Lockable) -> bool:
        """Try to unlock a lockable object using inventory contents.

        Args:
            lockable (Lockable): Lockable target object.

        Returns:
            bool: True if unlocked, otherwise False.
        """
        print("\nThe " + lockable.get_display_name() + " is locked.", end='')
        key_id = lockable.get_key_id()
        if key_id is None:
            print(" It does not seem to have a keyhole.")
            return False

        key = self.game_world.get_inventory().contains(key_id)
        if key is not None:
            if key.get_use_text():
                print(".. but you have the " + key.get_display_name() + ".")
                print_line(f"\n{key.get_use_text()}\n\n")
            else:
                print(".. but you have the " + key.get_display_name() + ", so you unlock it.")

            lockable.unlock(key.get_object_id())
            lockable.set_open()

            if key.is_destroyed_on_use():
                print(f"The {key.get_name()} is destroyed in the process.")
                self.game_world.get_inventory().remove_item(key.get_name())

            return True

        print(" You do not have the required item to open it.")
        return False

    def try_npc_reward_exchange(self, npc: NPC, item: Item) -> bool:
        """Attempt to trade an item with a reward-giving NPC.

        Args:
            npc (NPC): NPC to interact with.
            item (Item): Inventory item offered to the NPC.

        Returns:
            bool: True if the exchange was completed, otherwise False.
        """
        if not npc.gives_reward() or npc.has_given_reward():
            return False

        required_item_id = npc.get_required_item()
        if required_item_id is None or item.get_object_id() != required_item_id:
            return False

        item_name = item.get_display_name()
        character_name = npc.get_display_name()
        print((f"\nYou give the {item_name} to {character_name}."))

        self.game_world.get_inventory().remove_item(item.get_name())

        reward_text = f"{npc.get_reward_phrase()} {npc.get_reward_text(item_name)}"
        print_line(reward_text)

        reward_item: Item | None = npc.remove_reward_item()
        if reward_item is not None:
            self.game_world.get_inventory().add_item(reward_item)
            print((f"\n\n{character_name} gives you the {reward_item.get_display_name()}."))

        if npc.does_disappear():
            self.game_world.get_current_room().remove_character(npc.get_name())
            print(f"The {character_name} leaves.")

        return True

    def loading(self, filename: str | None) -> None:
        """Run initial world loading sequence.

        Args:
            filename (str | None): Optional world filename to load directly.
        """
        loaded = False
        while not loaded:
            if filename is None:
                success = self.load_world()
                if success is False:
                    return
                loaded = True
            else:
                self.load_world_from_file(filename)
                loaded = True

    def run(self, filename: str | None) -> None:
        """Run the game loop for a selected world.

        Args:
            filename (str | None): Optional world filename passed from CLI.
        """

        self.loading(filename)

        # Main game loop
        status = "continue"
        while status == "continue":

            print_input("\n::> Enter a command: ", end="")
            input_text = input()
            parsed_command = parse_command(input_text)
            input_text = parsed_command.normalized_text
            command = parsed_command.command

            if command == Commands.NONE:
                print("\nPlease enter a command.")

            elif command == Commands.HELP:
                print_file("help.txt")

            elif command == Commands.COMMANDS:
                print_file("commands.txt")

            elif command == Commands.HINT:
                # pick a random number between zero and self.hints.length - 1 and print the hint at that index
                hint_index = random.randint(0, len(self.hints) - 1)
                print_hint(f"\n{self.hints[hint_index]}")

            elif command == Commands.LOOK_AROUND:
                self.look_around()

            elif command == Commands.INVENTORY:
                self.game_world.get_inventory().list_items()

            elif command == Commands.EXIT:
                self.confirm_quit()
                if self.quit:
                    break

            elif command == Commands.NEW_GAME:
                self.confirm_new_game()

            elif command == Commands.RESTART:
                self.confirm_restart()

            elif command == Commands.GOALS:
                self.game_world.list_goals()

            elif command == Commands.LOCATION:
                room_name = self.game_world.current_room.get_name()
                zone_name = self.game_world.current_zone.get_description()
                first_char = zone_name[0].lower()
                zone_name = first_char + zone_name[1:len(zone_name)]
                print_line(f"\nYou are in the {room_name}, in {zone_name}.\n")

            elif command == Commands.ABOUT:
                print(f"\n{self.game_world.get_description()}")

            elif command == Commands.WHO_AM_I:
                name = self.game_world.get_player().get_name()
                description = self.game_world.get_player().get_description()

                if name or description:
                    print("")
                    output = ""
                    if name:
                        output += f"You are {name}. "
                    if description:
                        output += f"{description}"
                    print_line(f"{output}\n")
                else:
                    print("\nHow am I supposed to know?")

            elif command == Commands.LIST_CONNECTIONS:
                self.game_world.current_room.list_connections()

            elif command == Commands.LIST_CHARACTERS:
                self.game_world.current_room.list_characters()

            elif command == Commands.MOVE:
                direction = parsed_command.target
                if not direction:
                    print("\nPlease specify a direction or object.")
                elif parsed_command.matched_alias == "push" or (
                    parsed_command.matched_alias == "move" and get_opposite(direction) is None
                ):
                    self.move_object(direction)
                else:
                    connection: Connection | None = self.game_world.get_current_room().get_connection(direction)
                    if connection is not None:
                        go_on = False

                        if isinstance(connection, Door):
                            if connection.is_locked():
                                go_on = self.unlock(connection)
                            else:
                                go_on = True
                        else:
                            go_on = True

                        if go_on:
                            self.game_world.set_current_room(connection.get_destination())
                            destination = self.game_world.get_current_room().get_display_name()

                            enter_direction = get_opposite(direction)
                            if enter_direction is not None:
                                self.game_world.get_current_room().enter_from(enter_direction)

                            door_name = connection.get_display_name()
                            print(f"\nYou move {direction} through the {door_name}, into the {destination}.")

                    else:
                        print("\nYou cannot go " + direction)

            elif command == Commands.INSPECT:
                item_name = parsed_command.target
                if item_name:

                    item = self.game_world.current_room.contains_item(item_name)
                    if item is not None:
                        print_line(f"\n{item.get_description()}\n")
                        if isinstance(item, Container):
                            if item.is_open():
                                item.list_contents()
                        continue

                    door: Connection | None
                    door = self.game_world.current_room.get_connection_by_name(item_name)
                    if door is not None:
                        direction = door.get_direction()
                        name = door.get_display_name()
                        description = door.get_description()
                        print_line(f"\nTo the {direction} is the {name}. {description}\n")

                        if isinstance(door, Door):
                            if door.is_open():
                                destination_id: int = door.get_destination()
                                destination_room = self.game_world.get_room(destination_id)
                                if destination_room is not None:
                                    destination_name = destination_room.get_display_name()
                                    print(f"It leads to {destination_name}.")
                            else:
                                if door.get_key_id() and door.is_locked():
                                    print("\nIt is locked.")
                                else:
                                    print("\nIt is unlocked.")

                        continue

                    direction = item_name
                    connection = self.game_world.get_current_room().get_connection(direction)
                    if connection is not None:
                        print(f"\nTo the {connection.get_direction()} is the {connection.get_display_name()}.")
                        print(connection.get_description())
                        continue

                    item = self.game_world.get_inventory().contains(item_name)
                    if item is not None:
                        print_line(f"\n{item.get_description()}\n")
                        if isinstance(item, Container):
                            if item.is_open():
                                item.list_contents()
                        continue

                    nearby_character: NPC | None
                    nearby_character = self.game_world.current_room.contains_character(item_name)
                    if nearby_character is not None:
                        print_line(f"\n{nearby_character.get_description()}\n")
                        continue

                    if direction in ["north", "south", "east", "west"]:
                        print(f"\nThere is nothing of note to the {direction}.")
                        continue
                    if direction == "up":
                        print("\nThere is nothing of note above you.")
                        continue
                    if direction == "down":
                        print("\nThere is nothing of note on the floor.")
                        continue

                    print("\nThere is no " + item_name + " nearby.")
                else:
                    print("\nPlease specify a target.")

            elif command == Commands.TAKE:
                item_name = parsed_command.target
                if item_name:

                    item = self.game_world.current_room.contains_item(item_name)
                    if item is not None:
                        if item.is_moveable():
                            self.game_world.get_inventory().add_item(item)
                            self.game_world.current_room.remove_item(item_name)
                            print(f"\nYou pick up the {item.get_display_name()}.")
                        else:
                            print(f"\nYou cannot pick up the {item_name}.")
                    else:
                        check_container: Container | None = None
                        for inventory_item in self.game_world.get_inventory().get_items():
                            if isinstance(inventory_item, Container) and inventory_item.is_open():
                                item = inventory_item.contains(item_name)
                                if item is not None:
                                    check_container = inventory_item
                                    break

                        if item is not None and check_container is not None:
                            if item.is_moveable():
                                check_container.remove(item_name)
                                self.game_world.get_inventory().add_item(item)
                                print(f"\nYou pick up the {item.get_display_name()}.")
                            else:
                                print(f"\nYou cannot pick up the {item_name}.")
                        else:
                            target_character: NPC | None
                            target_character = self.game_world.current_room.contains_character(item_name)
                            if target_character is not None:
                                print(f"\nYou cannot pick up the {item_name}.")
                            else:
                                print(f"\nThere is no {item_name} nearby.")
                else:
                    print("\nPlease specify a target item.")

            elif command == Commands.DROP:
                item_name = parsed_command.target
                if item_name:

                    item = self.game_world.get_inventory().contains(item_name)
                    if item is not None:
                        self.game_world.get_inventory().remove_item(item_name)
                        self.game_world.current_room.add_item(item)
                        print("\nYou drop the " + item.get_display_name())
                    else:
                        print("\nThere is no " + item_name + " in your inventory.")
                else:
                    print("\nSpecify a target item")

            elif command == Commands.USE:
                item_name = parsed_command.target
                if item_name:

                    used = False

                    item = self.game_world.get_inventory().contains(item_name)
                    if item is not None:
                        room_connection: RoomConnection | None
                        for room_connection in self.game_world.current_room.connections:
                            locked_door = room_connection["connection"]
                            if isinstance(locked_door, Door) and locked_door.is_locked():
                                used = self.use_key(item, locked_door)
                                if used:
                                    break
                        for container in self.game_world.current_room.items:
                            if isinstance(container, Container) and container.is_locked():
                                used = self.use_key(item, container)
                                if used:
                                    break
                        for character in self.game_world.current_room.characters:
                            if self.try_npc_reward_exchange(character, item):
                                used = True
                                break
                        if not used:
                            print(f"\nYou cannot use the {item_name} here.")
                    else:
                        print(f"\nYou are not carrying a {item_name}.")
                else:
                    print("\nSpecify a target item.")

            elif command == Commands.OPEN:
                item_name = parsed_command.target
                if item_name:

                    found_target = False

                    item = self.game_world.current_room.contains_item(item_name)
                    if item is None:
                        item = self.game_world.get_inventory().contains(item_name)

                    if item is not None:
                        found_target = True
                        if isinstance(item, Container):
                            if item.is_locked():
                                self.unlock(item)
                            elif item.is_open():
                                print(f"\nThe {item_name} is already open.")
                                item.list_contents()
                            else:
                                print(f"\nYou open the {item_name}.")
                                item.set_open()
                                item.list_contents()
                        else:
                            print(f"\nYou cannot open the {item_name}.")

                    if not found_target:
                        door = self.game_world.current_room.get_connection_by_name(item_name)
                        if door is not None:
                            found_target = True
                            if isinstance(door, Door):
                                if door.is_locked():
                                    self.unlock(door)
                                else:
                                    destination_id = door.get_destination()
                                    destination_room = self.game_world.get_room(destination_id)
                                    if destination_room is not None:
                                        destination = destination_room.get_display_name()
                                    else:
                                        destination = "an unknown destination"
                                    if door.is_open():
                                        print(f"\nThe {item_name} is open. It leads to {destination}.")
                                    else:
                                        door.set_open()
                                        print(f"\nYou open the {item_name}. It leads to {destination}.")
                            else:
                                print(f"You do not need to open the {item_name}.")

                    if not found_target:
                        print(f"\nThere is no {item_name} nearby.")
                else:
                    print("\nPlease specify a target item.")

            elif command == Commands.UNLOCK:
                item_name = parsed_command.target
                if item_name:

                    item = self.game_world.current_room.contains_item(item_name)
                    if item is not None:
                        if isinstance(item, Container):
                            if item.is_locked():
                                self.unlock(item)
                            else:
                                print("\nThe " + item_name + " is not locked.")
                        else:
                            print(f"\nYou don't need to unlock the {item_name}.")

                    door = self.game_world.current_room.get_connection_by_name(item_name)
                    if door is not None:
                        if isinstance(door, Door):
                            if door.is_locked():
                                self.unlock(door)
                            else:
                                print(f"The {item_name} is not locked.")
                        else:
                            print(f"You don't need to unlock the {item_name}.")
                else:
                    print("\nSpecify a target item.")

            elif command == Commands.TALK:
                item_name = parsed_command.target
                if item_name:

                    npc: NPC | None
                    npc = self.game_world.current_room.contains_character(item_name)
                    if npc is not None:
                        if npc.gives_reward():
                            if npc.has_given_reward():
                                print_line(npc.get_post_reward_phrase())
                            else:
                                required_item_id = npc.get_required_item()
                                if required_item_id is not None:
                                    required_item = self.game_world.get_inventory().contains(required_item_id)
                                    if required_item is not None:
                                        self.try_npc_reward_exchange(npc, required_item)
                                    else:
                                        print(npc.get_greeting())
                                else:
                                    print(npc.get_greeting())
                        else:
                            print(npc.get_greeting())
                    else:
                        print(f"\nThere is no {item_name} to talk to.")
                else:
                    print("Who do you want to talk to?")
            else:
                print_error(f"\"{input_text}\" is not a valid command.")

            status = self.game_world.check_goals()

        if self.quit is not True:
            if status == "win":
                print_chars("#")
                print_centered("Congratulations")
                print_chars("#")
                print(f"You have completed {self.game_world.get_name()}.")
                print("You will now return to the main menu.\n")
                input("Press any key to continue...")
                self.run(None)
            else:
                print_chars("#")
                print_centered("Oh No!")
                print_chars("#")
                print(f"You have failed to complete {self.game_world.get_name()}.")
                print("Would you like to restart, pick a new game or quit?\n")

                while True:
                    print_input("::> ", end="")
                    input_text = input()

                    if input_text == "exit":
                        print("")
                        break
                    if input_text == "new game":
                        print("\nExiting current game...\n")
                        self.run(None)
                        break
                    if input_text == "restart":
                        print("\nRestarting current game...")
                        filename = self.game_world.get_filename()
                        self.run(filename)
                        break

                    print("You may choose: \"exit\", \"new game\" or \"restart\".")
        else:
            pass

    def load_world_from_file(self, filename: str) -> None:
        """Load a world from file and print intro text.

        Args:
            filename (str): World filename in the games directory.
        """
        self.game_world = load_world(filename, self)
        world_name = self.game_world.get_name()
        author_name = self.game_world.get_author()
        author_tag = self.game_world.get_author_tag()

        author_info = f"by {author_name}"
        if author_tag:
            author_info += f" ({author_tag})"

        load_commands()

        print_chars("~")
        print_ascii_art(world_name, font=self.title_font, centered=True)
        print_centered(author_info)
        if self.game_world.get_version():
            print("")
            print_centered(f"Version: {self.game_world.get_version()}")
        print_chars("~")

        print_line(self.game_world.get_description() + "\n")
        print_line(f"\n{self.game_world.get_player().get_introduction()}\n")
        print_line(f"\n{self.game_world.get_opening_text()}\n")
        print_hint("\nHINT: A good first move might be to \"Look Around\"!")

    def load_world(self) -> bool:
        """Prompt the player to choose and load a world file.

        Returns:
            bool: True if a world was loaded, False if user quit.
        """

        print_chars('#')
        print_file("logo.txt")
        print_chars('#')
        print("\nWelcome to the 'Spirit of Adventure' Text Adventure Game Engine!\n")
        print_hint("Tip: Type \"help\" at any point if you get stuck.\n")

        print("Learn more about the game engine the link below:")
        print_link("https://github.com/mdsimpson42/spirit-of-adventure")

        print("First, please enter the name of the adventure you would like to play.")
        print("Too see the list of available games, type \"games\".\n")

        games = []

        file_type = ".json"
        suffix_length = len(file_type)

        for file in listdir(GAMES_PATH):
            if file.endswith(file_type):
                game_name = file[:len(file)-suffix_length]

                with open(GAMES_PATH + "/" + file, encoding="utf-8") as game_file:
                    game_params = json.load(game_file)

                games.append({
                    "file_name": game_name,
                    "title": game_params.get("title", game_name),
                    "genre": game_params.get("genre"),
                    "author": game_params.get("author")
                })

        while True:
            print_input("::> Choose your adventure: ", end="")
            input_text = input()

            if input_text == "games":
                print("\nThe available games are:\n")

                idx = 1
                for game in games:
                    game_title = game["title"]
                    game_genre = game.get("genre")
                    game_author = game.get("author")
                    print(f"{idx} - \"{game_title}\" by {game_author} [{game_genre}]")
                    idx += 1

                print_hint("\nHINT: You can select games by name or ID.\n")
            elif input_text == "help":
                print_file("help.txt")
                print("")
            elif input_text == "quit" or input_text == "exit":
                print("\nGoodbye!\n")
                return False
            elif string_to_int(input_text):
                idx = int(input_text)
                if 0 < idx <= len(games):
                    self.load_world_from_file(games[idx-1]["file_name"] + file_type)
                    break
                print_error("\nInvalid Game ID - Please enter a number between 1 and "+str(len(games))+".\n")
            elif input_text == "":
                pass
            else:
                found: bool = False
                for game in games:
                    if input_text in [game["title"], game["file_name"]]:
                        self.load_world_from_file(game["file_name"] + file_type)
                        found = True
                        break
                else:
                    print_error("\nGame not found - Please check your spelling!\n")

                if found:
                    break

        return True

    def target_error(self) -> None:
        """ Print standard error for commands missing a target. """
        print_error("Please specify a target.")
        print_error("i.e. \"move north\", not just \"move\" or \"use key\", not just \"use\".")
