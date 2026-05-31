""" A Door is a Connection that may be closed or locked """

from typing import Any

from source.entities.connection import Connection
from source.entities.lockable import Lockable


class Door(Connection, Lockable):
    """ A Door between two rooms. Can be closed or locked. """

    def __init__(self, **params: Any) -> None:
        """Initialize a door.

        Args:
            **params (Any): Door properties from the world file.
        """
        Connection.__init__(self, **params)
        Lockable.__init__(self, **params)

    def set_open(self) -> None:
        """Open the door and clear any locked state. """
        self.locked = False
        super().set_open()
