""" The Game Engine """

from os import listdir

from source.game.game_world import GameWorld
from source.entities.connection import Connection
from source.entities.container import Container
from source.entities.door import Door
from source.entities.npc import NPC
from source.entities.item import Item
from source.game.commands import Commands, get_command, load_commands
from source.utilities.world_builder import load_world
from source.utilities.string_utils import string_to_int, get_opposite, print_line
from source.utilities.file_utils import print_file

GAMES_PATH = "games"

class GameEngine:
    """ The Game Engine """
    def __init__(self):
        """ Constructor """
        self.game_world: GameWorld = None
        self.running = True
        self.quit = False

    def look_around(self):
        """ Examine the current room """
        self.game_world.examine_current_room()

    def confirm_quit(self):
        """ Confirm whether the player wants to quit """
        print("\nAre you sure you want to exit? (\"yes\" to confirm)\n")
        print("::> ", end="")
        response = input()
        if response == "yes":
            self.quit = True
            print("")
            return
        print("\nResuming game.")

    def confirm_new_game(self):
        """ Confirm if the player wants to play a different game and load if yes """
        print("\nAre you sure you want to play a new game? (\"yes\" to confirm)\n")
        print("::> ", end="")
        response = input()
        if response == "yes":
            print("\nExiting current game...\n")
            self.load_world()
        else:
            print("\nResuming game.")

    def confirm_restart(self):
        """ Restart the game"""
        print("\nAre you sure you want to restart the game? (\"yes\" to confirm)\n")
        print("::> ", end="")
        response = input()
        if response == "yes":
            print("\nRestarting current game...")
            filename = self.game_world.get_filename()
            self.load_world_from_file(filename)
        else:
            print("\nResuming game.")

    def run(self, filename):
        """ Run the game - (optional) pass filename from command line parameters """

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

        status = "continue"
        while status == "continue":

            print("\n::> Enter a command: ", end="")
            input_text = input()                                                       # get input
            input_text = ''.join(e for e in input_text if e.isalnum() or e == ' ')     # remove special characters
            input_text = " ".join(input_text.split())                                  # remove extraneous spaces
            input_text = input_text.lower()                                            # to lower case

            commands = input_text.split(' ')
            command = get_command(input_text)

            if command == Commands.NONE:
                print("\nPlease enter a command.")

            elif command == Commands.HELP:
                print_file("help.txt")

            elif command == Commands.COMMANDS:
                print_file("commands.txt")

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
                print_line(f"\nYou are in the {self.game_world.current_room.get_name()}.")

            elif command == Commands.ABOUT:
                print(f"\n{self.game_world.get_description()}")

            elif command == Commands.WHO_AM_I:
                description = self.game_world.get_player().get_description()
                if description:
                    print(f"\n{description}")
                else:
                    print("\nHow am I supposed to know?")

            elif command == Commands.LIST_CONNECTIONS:
                print(self.game_world.current_room.list_connections())

            elif command == Commands.LIST_CHARACTERS:
                print(self.game_world.current_room.list_characters())

            elif command == Commands.MOVE:
                if len(commands) > 1:
                    direction = commands[1]
                    connection: Connection
                    connection = self.game_world.get_current_room().get_connection(direction)
                    if connection is not None:
                        go_on = False

                        if isinstance(connection, Door):
                            if connection.is_locked():
                                print("\nThe " + connection.get_display_name() +" is locked.", end='')
                                key = self.game_world.get_inventory().contains(connection.get_key_id())
                                if key is not None:
                                    if key.get_use_text():
                                        print(".. but you have the " + key.get_display_name() + ".")
                                        print_line(f"\n{key.get_use_text()}\n")
                                    else:
                                        print(".. but you have the " + key.get_display_name() + ", so you unlock it.")

                                    connection.unlock(key.get_object_id())
                                    connection.set_open()
                                    if key.is_destroyed_on_use():
                                        print(f"The {key.get_name()} is destroyed in the process.")
                                        self.game_world.get_inventory().remove_item(key.get_name())

                                    go_on = True
                                else:
                                    print(" You do not have the required item to open it.")
                            else:
                                go_on = True
                        else:
                            go_on = True

                        if go_on:
                            self.game_world.set_current_room(connection.get_destination())
                            destination = self.game_world.get_current_room().get_display_name()

                            enter_direction = get_opposite(direction)
                            self.game_world.get_current_room().enter_from(enter_direction)

                            door_name = connection.get_display_name()
                            print(f"\nYou move {direction} through the {door_name}, into the {destination}.")

                    else:
                        print("\nYou cannot go " + direction)
                else:
                    print("\nPlease specify a direction.")

            elif command == Commands.INSPECT:
                if "the" in commands:
                    commands.remove("the")
                if "at" in commands:
                    commands.remove("at")

                if len(commands) > 1:
                    item_name = commands[1]

                    if len(commands) > 2:
                        for i in range (2, len(commands)):
                            item_name += " " + commands[i]

                    item = self.game_world.current_room.contains_item(item_name)
                    if item is not None:
                        print("\n"+item.get_description())
                        if isinstance(item, Container):
                            if item.is_open():
                                item.list_contents()
                        continue

                    door: Connection
                    door = self.game_world.current_room.get_connection_by_name(item_name)
                    if door is not None:
                        print(f"\nTo the {door.get_direction()} is the {door.get_display_name()}.")
                        print(door.get_description())

                        if isinstance(door, Door):
                            if door.is_open():
                                destination = door.get_destination()
                                destination_name = self.game_world.get_room(destination).get_display_name()
                                print(f"It leads to {destination_name}.")
                            else:
                                if door.get_key_id() and door.is_locked():
                                    print("It is locked.")
                                else:
                                    print("It is unlocked.")

                        continue

                    item = self.game_world.get_inventory().contains(item_name)
                    if item is not None:
                        print("\n" + item.get_description())
                        continue

                    character = self.game_world.current_room.contains_character(item_name)
                    if character is not None:
                        print_line("\n" + character.get_description())
                        continue

                    print("\nThere is no " + item_name + " nearby.")
                else:
                    print("\nPlease specify a target.")

            elif command == Commands.TAKE:
                if "the" in commands:
                    commands.remove("the")
                if "up" in commands:
                    commands.remove("up")

                if len(commands) > 1:
                    item_name = commands[1]

                    if len(commands) > 2:
                        for i in range (2, len(commands)):
                            item_name += " " + commands[i]

                    item = self.game_world.current_room.contains_item(item_name)
                    if item is not None:
                        if item.is_moveable():
                            self.game_world.get_inventory().add_item(item)
                            self.game_world.current_room.remove_item(item_name)
                            print(f"\nYou pick up the {item.get_display_name()}.")
                        else:
                            print(f"\nYou cannot pick up the {item_name}.")
                    else:
                        character = self.game_world.current_room.contains_character(item_name)
                        if character is not None:
                            print(f"\nYou cannot pick up the {item_name}.")
                        else:
                            print(f"\nThere is no {item_name} nearby.")
                else:
                    print("\nPlease specify a target item.")

            elif command == Commands.DROP:
                if "the" in commands:
                    commands.remove("the")
                if "down" in commands:
                    commands.remove("down")

                if len(commands) > 1:
                    item_name = commands[1]

                    if len(commands) > 2:
                        for i in range (2, len(commands)):
                            item_name += " " + commands[i]

                    if "the" in commands:
                        commands.remove("the")

                    item = self.game_world.get_inventory().contains(item_name)
                    if item is not None:
                        self.game_world.get_inventory().remove_item(item_name)
                        self.game_world.current_room.add_item(item)
                        print("\nYou drop up the " + item.get_display_name())
                    else:
                        print("\nThere is no " + item_name + " in your inventory.")
                else:
                    print("\nSpecify a target item")

            elif command == Commands.USE:
                if "the" in commands:
                    commands.remove("the")

                if len(commands) > 1:
                    item_name = commands[1]

                    if len(commands) > 2:
                        for i in range (2, len(commands)):
                            item_name += " " + commands[i]

                    used = False

                    item = self.game_world.get_inventory().contains(item_name)
                    if item is not None:
                        for connection in self.game_world.current_room.connections:
                            door = connection["connection"]
                            if isinstance(door, Door) and door.is_locked():
                                if item.get_object_id() == door.get_key_id():
                                    door.unlock(door.get_key_id())

                                    if item.get_use_text():
                                        print_line(f"\n{item.get_use_text()}")
                                    else:
                                        print(f"\nYou use the {item_name} to open {door.get_display_name()}")

                                    if item.is_destroyed_on_use():
                                        print(f"The {item_name} is destroyed in the process.")
                                        self.game_world.get_inventory().remove_item(item.get_name())
                                    used = True

                                    break
                        for container in self.game_world.current_room.items:
                            if isinstance(container, Container) and container.is_locked():
                                if item.get_object_id() == container.get_key_id():
                                    container.unlock(container.get_key_id())

                                    if item.get_use_text():
                                        print_line(f"\n{item.get_use_text()}")
                                    else:
                                        print(f"\nYou use the {item_name} to open {container.get_name}.")

                                    if item.is_destroyed_on_use():
                                        print(f"The {item_name} is destroyed in the process.")
                                        self.game_world.get_inventory().remove_item(item.get_name())
                                    used = True
                                    break
                        for character in self.game_world.current_room.characters:
                            if character.gives_reward():
                                if item.get_object_id() == character.get_required_item():
                                    if not character.has_given_reward():
                                        print((f"\nYou give the {item.get_display_name()}"
                                            f" to {character.get_display_name()}."))

                                        self.game_world.get_inventory().remove_item(item.get_name())

                                        print(character.get_reward_phrase())
                                        reward: Item = character.remove_reward_item()
                                        self.game_world.get_inventory().add_item(reward)
                                        print((f"{character.get_display_name()}"
                                            f" gives you the {reward.get_display_name()}."))

                                        used = True
                                        break
                        if not used:
                            print(f"\nYou cannot use the {item_name} here.")
                    else:
                        print(f"\nYou are not carrying a {item_name}.")
                else:
                    print("\nSpecify a target item.")

            elif command == Commands.OPEN:
                if "the" in commands:
                    commands.remove("the")

                if len(commands) > 1:
                    item_name = commands[1]

                    if len(commands) > 2:
                        for i in range (2, len(commands)):
                            item_name += " " + commands[i]

                    item = self.game_world.current_room.contains_item(item_name)
                    if item is not None:
                        if isinstance(item, Container):
                            if item.is_locked():
                                print("\nThe " + item_name +" is locked.")

                                key = self.game_world.get_inventory().contains(item.get_key_id())
                                if key is not None:
                                    if key.get_use_text():
                                        print(".. but you have the " + key.get_display_name() + ".")
                                        print_line(f"\n{key.get_use_text()}\n")
                                    else:
                                        print(".. but you have the " + key.get_display_name() + ", so you unlock it.")
                                    item.unlock(key.get_object_id())
                                    item.set_open()
                                    if key.is_destroyed_on_use():
                                        print(f"The {key.get_name()} is destroyed in the process.")
                                        self.game_world.get_inventory().remove_item(item.get_name())
                                else:
                                    print("You do not have the required item to open it.")
                                    item.set_open()
                            else:
                                print(f"You open the {item_name}.")
                                item.set_open()
                        else:
                            print(f"You cannot open the {item_name}.")

                    door = self.game_world.current_room.get_connection_by_name(item_name)
                    if door is not None:
                        if isinstance(door, Door):
                            if door.is_locked():
                                print("\nThe " + item_name + " is locked.", end='')
                                key = self.game_world.get_inventory().contains(door.get_key_id())
                                if key is not None:
                                    if key.get_use_text():
                                        print(".. but you have the " + key.get_display_name() + ".")
                                        print_line(f"\n{key.get_use_text()}\n")
                                    else:
                                        print(".. but you have the " + key.get_display_name() + ", so you unlock it.")
                                    door.unlock(key.get_object_id())
                                    door.set_open()
                                    if key.is_destroyed_on_use():
                                        print(f"The {key.get_name()} is destroyed in the process.")
                                        self.game_world.get_inventory().remove_item(key.get_name())
                                else:
                                    print("You do not have the required item to open it.")
                            else:
                                destination = door.get_destination()
                                destination = self.game_world.get_room(destination).get_display_name()
                                if door.is_open():
                                    print(f"\nThe {item_name} is open. It leads to {destination}.")
                                else:
                                    print(f"\nYou open the {item_name}. It leads to {destination}.")
                        else:
                            print(f"You do not need to open the {item_name}.")
                else:
                    print("\nPlease specify a target item.")

            elif command == Commands.UNLOCK:
                if "the" in commands:
                    commands.remove("the")

                if len(commands) > 1:
                    item_name = commands[1]

                    if len(commands) > 2:
                        for i in range (2, len(commands)):
                            item_name += " " + commands[i]

                    item = self.game_world.current_room.contains_item(item_name)
                    if item is not None:
                        if isinstance(item, Container):
                            if item.is_locked():
                                key = self.game_world.get_inventory().contains(item.get_key_id())
                                if key is not None:
                                    item.unlock(key.get_object_id())
                                    if item.get_use_text():
                                        print_line(f"\n{item.get_use_text()}")
                                    else:
                                        print(f"\nYou use the {key.get_display_name()} to unlock the {item_name}.")
                                else:
                                    print(f"\nYou do not have the required item to open the {item_name}.")
                            else:
                                print("\nThe " + item_name + " is not locked.")
                        else:
                            print(f"\nYou don't need to unlock the {item_name}.")

                    door = self.game_world.current_room.get_connection_by_name(item_name)
                    if door is not None:
                        if isinstance(door, Door):
                            if door.is_locked():
                                key = self.game_world.get_inventory().contains(door.get_key_id())
                                if key is not None:
                                    door.unlock(key.get_object_id())
                                    if item.get_use_text():
                                        print_line(f"\n{item.get_use_text()}")
                                    else:
                                        print(f"\nYou use the {key.get_display_name()} to unlock the {item_name}.")
                                else:
                                    print(f"You do not have the required item to open the {item_name}.")
                            else:
                                print(f"The {item_name} is not locked.")
                        else:
                            print(f"You don't need to unlock the {item_name}.")
                else:
                    print("\nSpecify a target item.")

            elif command == Commands.TALK:

                if "to" in commands:
                    commands.remove("to")
                if "the" in commands:
                    commands.remove("the")

                if len(commands) > 1:
                    item_name = commands[1]

                    if len(commands) > 2:
                        for i in range (2, len(commands)):
                            item_name += " " + commands[i]

                    character: NPC = self.game_world.current_room.contains_character(item_name)
                    if character is not None:
                        if character.gives_reward():
                            if not character.has_given_reward():
                                item = self.game_world.get_inventory().contains(character.get_required_item())
                                if item is not None:
                                    print((f"\nYou give the {item.get_display_name()}"
                                            f" to {character.get_display_name()}."))

                                    self.game_world.get_inventory().remove_item(item.get_name())

                                    print(character.get_reward_phrase())
                                    reward: Item = character.remove_reward_item()
                                    self.game_world.get_inventory().add_item(reward)
                                    print((f"{character.get_display_name()}"
                                            f" gives you the {reward.get_display_name()}."))
                                else:
                                    print(character.get_greeting())
                            else:
                                print(character.get_post_reward_phrase())
                        else:
                            print(character.get_greeting())
                        continue

                    print(f"There is no {item_name} to talk to.")
                else:
                    print("Who do you want to talk to?")
            else:
                print(f"\"{input_text}\" is not a valid command.")

            status = self.game_world.check_goals()

        if self.quit is not True:
            if status == "win":
                print("\n#####################\n")
                print("   Congratulations")
                print("\n#####################\n")
                print(f"You have completed {self.game_world.get_name()}.")
                print("You will now return to the main menu.\n")
                input("Press any key to continue...")
                self.run(None)
            else:
                print("\n*********************\n")
                print("       Oh No!")
                print("\n*********************\n")
                print(f"You have failed to complete {self.game_world.get_name()}.")
                print("Would you like to restart, pick a new game or quit?\n")

                while True:
                    print("::> ", end="")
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

    def load_world_from_file(self, filename):
        """ Load the game world from the specified filename"""
        self.game_world = load_world(filename)
        world_name = self.game_world.get_name()

        load_commands()

        print("")
        decorator_string = ""
        for _ in range(0, len(world_name) + 18):
            decorator_string+="~"

        print(decorator_string)
        print("\n   Welcome to " + world_name + "\n")
        print(decorator_string+"\n")

        print_line(self.game_world.get_description())
        print(f"\nYou begin your adventure in {self.game_world.get_current_room().get_display_name()}.")
        print("\nHINT: A good first move might be to \"Look Around\"!")

    def load_world(self):
        """ Ask for input to load the game world """

        print("\n#####################################################################\n")
        print("          Welcome to the 'Spirit of Adventure' Game Engine           \n")
        print("#####################################################################")
        print("\nType \"help\" at any point if you get stuck.\n")

        print("First, please enter the name of the adventure you would like to play.")
        print("Too see the list of available games, type \"games\".\n")

        games = []

        file_type = ".json"
        suffix_length = len(file_type)

        for file in listdir(GAMES_PATH):
            if file.endswith(file_type):
                games.append(file[:len(file)-suffix_length])

        while True:
            print("::> Choose your adventure: ", end="")
            input_text = input()

            if input_text == "games":
                print("\nThe available games are:\n")

                idx = 1
                for game in games:
                    print(str(idx) + " - " + game)
                    idx += 1

                print("\nHINT: You can select games by name or ID.\n")
            elif input_text == "help":
                print_file("help.txt")
                print("")
            elif input_text == "quit":
                print("\nGoodbye!\n")
                return False
            elif string_to_int(input_text):
                idx = int(input_text)
                if 0 < idx <= len(games):
                    self.load_world_from_file(games[idx-1]+file_type)
                    break
                print("\nInvalid Game ID - Please enter a number between 1 and "+str(len(games))+".\n")
            elif input_text=="":
                pass
            else:
                found: bool = False
                for game in games:
                    if game == input_text:
                        self.load_world_from_file(game+file_type)
                        found = True
                        break
                else:
                    print("\nGame not found - Please check your spelling!\n")

                if found:
                    break

        return True

    def target_error(self):
        """ Error message when user doesn't specify a target"""
        print("Please specify a target.")
        print("i.e. \"move north\", not just \"move\".")

    def print_file(self, filename):
        """ Print the contents of a (help) file """
        print("Printing: " + filename)
