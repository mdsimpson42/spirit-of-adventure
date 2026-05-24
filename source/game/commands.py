""" Commands the player can use """ 

from enum import Enum
import json

commands_list = {}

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

def load_commands() -> None:
    """ Loading commands from data/commands.json """
    with open("data/commands.json", encoding="utf-8") as file:
        commands_list.update(json.load(file))

def get_command(input_text: str) -> Commands:
    """ Parse the input text and return a Command """
    result = Commands.INVALID

    if input_text == "":
        result = Commands.NONE
    elif input_text in commands_list:
        result = commands_list[input_text]
    else:
        commands = input_text.split(' ')
        command = commands[0]

        if command in commands_list:
            result = commands_list[command]

    return result
