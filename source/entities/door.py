""" A Door is a Connection that may be closed or locked """

from typing import Any

from source.entities.connection import Connection
from source.entities.lockable import Lockable


class Door(Connection, Lockable):
    """ A Door between two rooms """

    def __init__(self, **params: Any) -> None:
        Connection.__init__(self, **params)
        Lockable.__init__(self, **params)

    def set_open(self) -> None:
        self.locked = False
        super().set_open()
