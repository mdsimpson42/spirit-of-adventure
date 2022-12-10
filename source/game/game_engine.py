""" The Game Engine """

from os import listdir

from source.game.game_world import GameWorld
from source.game.world_builder import WorldBuilder
from source.utilities.string_utils import string_to_int
from source.entities.connection import Connection

MY_PATH = "games"

class GameEngine:
    """ The Game Engine """
    def __init__(self):
        """ Constructior """
        self.game_world: GameWorld = None
        self.running = True

    def run(self, filename):
        """ Run the game - (optional) pass filename from command line parameters """

        print("\n#####################################################################\n")
        print("          Welcome to the 'Spirit of Adventure' Game Engine           \n")
        print("#####################################################################")
        print("\nType \"help\" at any point if you get stuck.\n")

        loaded = False
        while not loaded:
            if filename is None:
                self.load_world()
                loaded = True
            else:
                self.load_world_from_file(filename)
                loaded = True

        while self.running:
            print("\n::> Enter a command: ", end="")
            input_text = input()

            if input_text == "":
                print("Please enter a command")
            elif input_text == "look around":
                print("")
                self.game_world.examine_current_room()
            elif input_text == "inventory":
                print("\nYour inventory contains:")
                self.game_world.inventory.list_items()
            else:
                commands = input_text.split(' ')

                if commands[0] == "go":
                    direction = commands[1]
                    connection: Connection
                    connection = self.game_world.get_current_room().get_connection(direction)
                    if connection is not None:
                        self.game_world.set_current_room(connection.get_destination())
                        destination = self.game_world.get_current_room().get_name()
                        print("\nYou move " + direction + " through the " + connection.get_name() + ", into the " + destination)
                    else:
                        print("\nYou cannot go " + direction)
                elif commands[0] == "examine":
                    item_name = commands[1]

                    if len(commands) > 2:
                        for i in range (2, len(commands)):
                            item_name += " " + commands[i]

                    item = self.game_world.current_room.contains_item(item_name)
                    if item is not None:
                        print(item.get_description())
                elif commands[0] == "pick" and commands[1] == "up":
                    item_name = commands[2]

                    if len(commands) > 3:
                        for i in range (3, len(commands)):
                            item_name += " " + commands[i]

                    item = self.game_world.current_room.contains_item(item_name)
                    if item is not None:
                        if item.is_moveable():
                            self.game_world.inventory.add_item(item)
                            self.game_world.current_room.remove_item(item_name)
                            print("You pick up the " + item.get_name())
                        else:
                            print("You cannot pick up the " + item.get_name())
                else:
                    print("\"" + input_text + "\" is not a valid command.")

    def load_world_from_file(self, filename):
        """ Load the game world from the specified filename"""
        world_builder = WorldBuilder()
        self.game_world = world_builder.load_world(filename)
        world_name = self.game_world.get_name()

        print("")
        decorator_string = ""
        for _ in range(0, len(world_name) + 18):
            decorator_string+="~"

        print(decorator_string)
        print("\n   Welcome to " + world_name + "\n")
        print(decorator_string+"\n")

        print(self.game_world.get_description())
        print("You begin your adventure in " + self.game_world.get_current_room().get_name() + ".")
        print("\nHINT: A good first move might be to \"Look Around\"!")

    def load_world(self):
        """ Ask for input to load the game world """

        print("First, please enter the name of the adventure you would like to play.")
        print("Too see the list of available games, type \"games\".\n")

        games = []

        file_type = ".json"
        suffix_length = len(file_type)

        for file in listdir(MY_PATH):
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
            elif string_to_int(input_text):
                idx = int(input_text)
                if 0 < idx <= len(games):
                    self.load_world_from_file(games[idx-1]+file_type)
                    break
                else:
                    print("Invalid Game ID - Please enter a number between 1 and "+str(len(games)))
            elif input_text=="":
                #do nothing
                print()
            else:
                for game in games:
                    if game == input_text:
                        self.load_world_from_file(game+file_type)
                        break
                else:
                    print("Game not found - Please check your spelling!")

    def target_error(self):
        """ Error message when user doesn't specify a target"""
        print("Please specify a target.")
        print("i.e. \"move north\", not just \"move\"")

    def print_file(self, filename):
        """ Print the cotentts of a (help) file """
        print("Prining: " + filename)
