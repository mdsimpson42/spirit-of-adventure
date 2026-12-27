""" Code to define the player character """

from source.player.inventory import Inventory


class Player:
    """ The player character """

    def __init__(self, name: str = "", description: str = "", inventory: Inventory | None = None) -> None:
        """Initialize player state.

        Args:
            name (str): Player name.
            description (str): Player description text.
            inventory (Inventory | None): Starting inventory, or a fresh one for this player.
        """
        self.name = name
        self.description = description
        self.inventory = inventory if inventory is not None else Inventory()

    def get_name(self) -> str:
        """Get the player's name.

        Returns:
            str: Current player name.
        """
        return self.name

    def set_name(self, name: str) -> None:
        """Set the player's name.

        Args:
            name (str): New player name.
        """
        self.name = name

    def set_description(self, description: str) -> None:
        """Set the player's description.

        Args:
            description (str): New player description.
        """
        self.description = description

    def get_description(self) -> str:
        """Get the player's description.

        Returns:
            str: Current player description.
        """
        return self.description
    
    def get_introduction(self) -> str:
        """Get the player's introduction text.

        Returns:
            str: Player introduction text.
        """

        introduction = "You are " + self.name
        if self.description:
            introduction += ". " + self.description

        return introduction

    def get_inventory(self) -> Inventory:
        """Get the player's inventory.

        Returns:
            Inventory: Inventory object for this player.
        """
        return self.inventory

    def set_inventory(self, inventory: Inventory) -> None:
        """Set the player's inventory object.

        Args:
            inventory (Inventory): New inventory instance.
        """
        self.inventory = inventory
