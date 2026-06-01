""" The base class for all Objects in the Game World """

from typing import Any


class Object:
    """ The base class for all objects in the game world """

    def __init__(self, **params: Any) -> None:
        """Initialize a world object from serialized parameters.

        Args:
            **params (Any): Object properties loaded from world data.
        """
        self.object_id: int = params["id"]
        self.display_name: str = params["name"]
        self.description: str = params["description"]

        name = params["name"].lower().split(' ')
        if "the" in name:
            name.remove("the")

        self.names: list[str] = []
        self.names.append(" ".join(name))

        if "alt-names" in params:
            self.names.extend(params["alt-names"])

    def __str__(self) -> str:
        """Return a human-readable string representation of the object.

        Returns:
            str: The object's simplified name and description.
        """
        return f"{self.names[0]} ({self.description})"

    def get_object_id(self) -> int:
        """Get the object identifier.

        Returns:
            int: The object's unique ID.
        """
        return self.object_id

    def get_name(self) -> str:
        """Get the primary simplified name used for command matching.

        Returns:
            str: The normalized searchable name.
        """
        return self.names[0]

    def get_alt_names(self) -> list[str]:
        """Get all searchable names for the object.

        Returns:
            list[str]: The primary and alternate names.
        """
        return self.names

    def get_display_name(self) -> str:
        """Get the display name shown to the player.

        Returns:
            str: The full display label for the object.
        """
        return self.display_name

    def get_description(self) -> str:
        """Get the object's descriptive text.

        Returns:
            str: Narrative description for the object.
        """
        return self.description

    def set_object_id(self, object_id: int) -> None:
        """Set the object identifier.

        Args:
            object_id (int): The new unique ID.
        """
        self.object_id = object_id

    def set_name(self, name: str) -> None:
        """Set the display name and rebuild searchable names.

        Args:
            name (str): New display name.
        """
        self.display_name = name

        split_name = name.lower().split(' ')
        if "the" in split_name:
            split_name.remove("the")

        self.names = [" ".join(split_name)]

    def set_alt_names(self, alt_names: list[str]) -> None:
        """Set alternate searchable names for the object.

        Args:
            alt_names (list[str]): Additional names that should match this object.
        """
        self.names = [self.get_name()]
        self.names.extend(alt_names)

    def set_display_name(self, display_name: str) -> None:
        """Set the display name shown in output text.

        Args:
            display_name (str): Human-friendly object name.
        """
        self.display_name = display_name

    def set_description(self, description: str) -> None:
        """Set the narrative description for the object.

        Args:
            description (str): New descriptive text.
        """
        self.description = description
