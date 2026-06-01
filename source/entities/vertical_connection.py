""" A class to represent a vertical connection - a hatch, ladder or rope """

from typing import Any

from source.entities.connection import Connection


class VerticalConnection(Connection):
    """ A vertical connection (up/down), such as a hatch, ladder, or rope. """

    def __init__(self, **params: Any) -> None:
        """Initialize a vertical connection.

        Args:
            **params (Any): Serialized connection fields.
        """
        super().__init__(**params)
        self.direction = ""
