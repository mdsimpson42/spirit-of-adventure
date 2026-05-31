""" A class to represent an Item that the player can interact with """

from typing import Any

from source.entities.object import Object


class Item(Object):
    """ An Item in the game world that the player can interact with. """

    def __init__(self, **params: Any) -> None:
        """Initialize an item from serialized parameters.

        Args:
            **params (Any): Item properties such as mobility, use text,
            and destruction behavior.
        """
        super().__init__(**params)

        if "moveable" in params:
            self.moveable: bool = params["moveable"]
        else:
            self.moveable = True

        if "destroyed-on-use" in params:
            self.destroyed_on_use: bool = params["destroyed-on-use"]
        else:
            self.destroyed_on_use = False

        if "use-text" in params:
            self.use_text: str | None = params["use-text"]
        else:
            self.use_text = None

    def is_moveable(self) -> bool:
        """Check whether the item can be picked up.

        Returns:
            bool: True when the player can pick up the item.
        """
        return self.moveable

    def set_moveable(self, moveable: bool) -> None:
        """Set whether the item can be picked up.

        Args:
            moveable (bool): Mobility flag.
        """
        self.moveable = moveable

    def is_destroyed_on_use(self) -> bool:
        """Check whether the item is consumed on use.

        Returns:
            bool: True if the item is destroyed after use.
        """
        return self.destroyed_on_use

    def set_destroyed_on_use(self, destroyed_on_use: bool) -> None:
        """Set whether the item is destroyed on use.

        Args:
            destroyed_on_use (bool): Consumption flag.
        """
        self.destroyed_on_use = destroyed_on_use

    def get_use_text(self) -> str | None:
        """Get optional narrative text shown when the item is used.

        Returns:
            str | None: Custom use text, or None when not set.
        """
        return self.use_text

    def set_use_text(self, use_text: str | None) -> None:
        """Set custom narrative text for using the item.

        Args:
            use_text (str | None): Message shown on use, or None to clear it.
        """
        self.use_text = use_text
