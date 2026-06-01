""" A Connection between two Rooms. """

from typing import Any

from source.entities.object import Object


class Connection(Object):
    """
        A connection between two Rooms (i.e. an archway or portal). The player may see
        and pass through a Connection. If you want the connection to be closed or locked,
        use a Door instead.
    """

    def __init__(self, **params: Any) -> None:
        """Initialize a connection.

        Args:
            **params (Any): Connection fields including destination and direction.
        """
        super().__init__(**params)

        self.destination: int = params["destination"]
        self.direction: str = params["direction"]

    def get_destination(self) -> int:
        """Get the destination room ID.

        Returns:
            int: ID of the destination room.
        """
        return self.destination

    def get_direction(self) -> str:
        """Get the travel direction for this connection.

        Returns:
            str: Direction keyword such as north, south, up, or down.
        """
        return self.direction

    def set_destination(self, destination: int) -> None:
        """Set the destination room ID.

        Args:
            destination (int): Target room ID.
        """
        self.destination = destination

    def set_direction(self, direction: str) -> None:
        """Set the direction used to traverse this connection.

        Args:
            direction (str): Direction keyword.
        """
        self.direction = direction
