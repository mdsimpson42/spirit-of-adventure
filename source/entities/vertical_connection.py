""" A class to represent a vertical connection - a hatch, ladder or rope """

from typing import Any

from source.entities.connection import Connection


class VerticalConnection(Connection):
    """ A vertical connection (up/down) """

    def __init__(self, **params: Any) -> None:
        super().__init__(**params)
        self.direction = ""
