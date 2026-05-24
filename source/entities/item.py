""" A class to represent an Item that the player can interact with """

from typing import Any

from source.entities.object import Object


class Item(Object):
    """ An Item """

    def __init__(self, **params: Any) -> None:
        super().__init__(**params)

        if "moveable" in params:
            self.moveable = params["moveable"]
        else:
            self.moveable = True

        if "destroyed-on-use" in params:
            self.destroyed_on_use = params["destroyed-on-use"]
        else:
            self.destroyed_on_use = False

        if "use-text" in params:
            self.use_text = params["use-text"]
        else:
            self.use_text = None

    def is_moveable(self) -> bool:
        """ Can the Item be picked up? """
        return self.moveable

    def set_moveable(self, moveable: bool) -> None:
        """ Set whether the Item can be picked up. """
        self.moveable = moveable

    def is_destroyed_on_use(self) -> bool:
        """ Is it a Single-use Item? """
        return self.destroyed_on_use

    def set_destroyed_on_use(self, destroyed_on_use: bool) -> None:
        """ Set single-use state for the Item. """
        self.destroyed_on_use = destroyed_on_use

    def get_use_text(self) -> str | None:
        """ Custom use text for the object. """
        return self.use_text

    def set_use_text(self, use_text: str | None) -> None:
        """ Set custom use text. """
        self.use_text = use_text
