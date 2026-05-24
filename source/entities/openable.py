""" An object that can be opened (but which does not require a key) """

from typing import Any

from source.entities.object import Object


class Openable(Object):
    """ A class to represent an object that can be opened, such as a Container or Door. """

    def __init__(self, **params: Any) -> None:
        super().__init__(**params)

        if "open" in params:
            self.open = params["open"]
        else:
            self.open = False

    def is_open(self) -> bool:
        """ Is the object open? """
        return self.open

    def set_open(self) -> None:
        """ Open the object """
        self.open = True

    def set_open_state(self, is_open: bool) -> None:
        """ Set open state """
        self.open = is_open
