""" A Lockable is an object (such as a Container or Door) that is opened with a key """

from typing import Any

from source.entities.openable import Openable


class Lockable(Openable):
    """ A Lockable Object """

    def __init__(self, **params: Any) -> None:
        super().__init__(**params)

        if "locked" in params:
            self.locked = params["locked"]
        else:
            self.locked = False

        if "key-id" in params:
            self.key_id = params["key-id"]
            self.locked = True
        else:
            self.key_id = False

    def is_locked(self) -> bool:
        """ Check if the Lockable is locked """
        return self.locked

    def set_locked(self, locked: bool) -> None:
        """ Set locked state """
        self.locked = locked

    def get_key_id(self) -> Any:
        """ Get the Key ID required to open the Lockable """
        return self.key_id

    def set_key_id(self, key_id: Any) -> None:
        """ Set required key id """
        self.key_id = key_id

    def unlock(self, key_id: Any) -> bool:
        """ Attempt to unlock the Lockable with the key """
        if key_id == self.key_id:
            self.locked = False

        return self.locked
