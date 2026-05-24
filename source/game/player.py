""" Code to define the player character """

from source.game.inventory import Inventory


class Player:
    """ The player character """

    def __init__(self, name: str = "", description: str = "", inventory: Inventory = Inventory()) -> None:
        self.name = name
        self.description = description
        self.inventory = inventory

    def get_name(self) -> str:
        """ Get Player Name """
        return self.name

    def set_name(self, name: str) -> None:
        """ Set Player Name """
        self.name = name

    def set_description(self, description: str) -> None:
        """ Get Player Description """
        self.description = description

    def get_description(self) -> str:
        """ Get Player Description """
        return self.description

    def get_inventory(self) -> Inventory:
        """ Get Player inventory"""
        return self.inventory

    def set_inventory(self, inventory: Inventory) -> None:
        """ Set Player inventory """
        self.inventory = inventory
