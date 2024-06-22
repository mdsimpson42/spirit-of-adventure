""" Commands the player can use """ 

from enum import Enum

class Commands(str, Enum):
    """ Player Commands """
    INVALID          = "Invalid"
    NONE             = "None"
    LOOK_AROUND      = "Look Around"
    INVENTORY        = "Inventory"
    EXIT             = "Exit"
    HELP             = "Help"
    NEW_GAME         = "New Game"
    COMMANDS         = "Commands"
    RESTART          = "Restart"
    GOALS            = "Goals"
    LOCATION         = "Location"
    ABOUT            = "About"
    WHO_AM_I         = "Who am I?"
    LIST_CONNECTIONS = "List Connections"
    LIST_CHARACTERS  = "List Characters"
    MOVE             = "Move"
    INSPECT          = "Inspect"
    TAKE             = "Take"
    DROP             = "Drop"
    USE              = "Use"
    OPEN             = "Open"
    UNLOCK           = "Unlock"
    TALK             = "Talk"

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
