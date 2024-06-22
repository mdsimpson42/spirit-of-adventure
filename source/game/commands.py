""" Commands the player can use """ 

from enum import Enum

class Commands(int, Enum):
    """ Player Commands """
    INVALID          = 0
    NONE             = 1
    LOOK_AROUND      = 8
    INVENTORY        = 2
    EXIT             = 3
    HELP             = 4
    NEW_GAME         = 5
    COMMANDS         = 6
    RESTART          = 7
    GOALS            = 9
    LOCATION         = 10
    ABOUT            = 11
    WHO_AM_I         = 12
    LIST_CONNECTIONS = 13
    LIST_CHARACTERS  = 14
    MOVE             = 15
    INSPECT          = 16
    TAKE             = 17
    DROP             = 18
    USE              = 19
    OPEN             = 20
    UNLOCK           = 21
    TALK             = 22

def get_command(input_text: str) -> Commands:
    """ Parse the input text and return a Command """
    result = Commands.INVALID

    if input_text == "":
        result = Commands.NONE
    elif input_text in ("look around", "examine room", "inspect room"):
        result = Commands.LOOK_AROUND
    elif input_text in ("inventory", "what am i carrying", "what's in my inventory", "what do i have"):
        result = Commands.INVENTORY
    elif input_text in ("exit", "quit"):
        result = Commands.EXIT
    elif input_text in ("help"):
        result = Commands.HELP
    elif input_text in ("commands"):
        result = Commands.COMMANDS
    elif input_text in ("restart", "reset", "start again"):
        result = Commands.RESTART
    elif input_text in ("new game"):
        result = Commands.NEW_GAME
    elif input_text in ("goals", "what do i do", "what do i need to do"):
        result = Commands.GOALS
    elif input_text in ("where am i", "what room am i in"):
        return Commands.LOCATION
    elif input_text in ("about"):
        result = Commands.ABOUT
    elif input_text in ("who am i"):
        result = Commands.WHO_AM_I
    elif input_text in ("where can i go"):
        result = Commands.LIST_CONNECTIONS
    elif input_text in ("who is here", "who else is here"):
        result = Commands.LIST_CHARACTERS
    else:
        commands = input_text.split(' ')
        command = commands[0]

        if command in ("go", "move", "walk"):
            result = Commands.MOVE
        elif command in ("examine", "inspect", "look"):
            result = Commands.INSPECT
        elif command in ("take", "grab", "pick"):
            result = Commands.TAKE
        elif command in ("drop", "discard", "put"):
            result = Commands.DROP
        elif command in ("use"):
            result = Commands.USE
        elif command in ("open"):
            result = Commands.OPEN
        elif command in ("unlock"):
            result = Commands.UNLOCK
        elif command in ("talk"):
            result = Commands.TALK

    return result
