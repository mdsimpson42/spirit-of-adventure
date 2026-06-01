""" An object that can be opened (but which does not require a key) """

from typing import Any

from source.entities.object import Object


class Openable(Object):
    """ A class to represent an object that can be opened, such as a Container or Door. """

    def __init__(self, **params: Any) -> None:
        """Initialize an openable object.

        Args:
            **params (Any): Serialized object properties, optionally including open state.
        """
        super().__init__(**params)

        if "open" in params:
            self.open: bool = params["open"]
        else:
            self.open = False

    def is_open(self) -> bool:
        """Check whether the object is open.

        Returns:
            bool: True if open, otherwise False.
        """
        return self.open

    def set_open(self) -> None:
        """ Mark the object as open. """
        self.open = True

    def set_open_state(self, is_open: bool) -> None:
        """Set the object's open state.

        Args:
            is_open (bool): Desired open state.
        """
        self.open = is_open
