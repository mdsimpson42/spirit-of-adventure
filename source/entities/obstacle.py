""" An obstacle that can be moved aside to reveal a hidden object. """

from typing import Any, Callable

from source.entities.item import Item


class Obstacle(Item):
    """ A room fixture that can be moved once, but never picked up. """

    def __init__(self, hidden_name: str, reveal: Callable[[], None], **params: Any) -> None:
        """Initialize an obstacle from a hidden object's 'hidden-by' definition.

        Args:
            hidden_name (str): Display name to announce when the obstacle moves.
            reveal (Callable): Adds the item or both ends of the connection to the world.
            **params (Any): Name, description, ID and optional alternate names.
        """
        super().__init__(**params)
        self.moveable = False
        self.hidden_name = hidden_name
        self._reveal: Callable[[], None] | None = reveal

    def move_aside(self) -> None:
        """Reveal the hidden object once and leave the obstacle out of the way."""
        name = self.get_display_name()
        if self._reveal is None:
            print(f"\nThe {name} has already been moved aside.")
            return

        self._reveal()
        self._reveal = None
        print(f"\nYou move the {name} aside, revealing the {self.hidden_name}.")
