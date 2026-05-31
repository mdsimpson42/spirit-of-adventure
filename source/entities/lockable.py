""" A Lockable is an object (such as a Container or Door) that is opened with a key """

from typing import Any

from source.entities.openable import Openable


class Lockable(Openable):
    """ A Lockable Object """

    def __init__(self, **params: Any) -> None:
        """Initialize a lockable object.

        Args:
            **params (Any): Serialized object properties, optionally including key and lock state.
        """
        super().__init__(**params)

        if "locked" in params:
            self.locked: bool = params["locked"]
        else:
            self.locked = False

        if "key-id" in params:
            self.key_id: int | None = params["key-id"]
            self.locked = True
        else:
            self.key_id = None
            self.locked = False

    def is_locked(self) -> bool:
        """Check whether the object is currently locked.

        Returns:
            bool: True if locked, otherwise False.
        """
        return self.locked

    def set_locked(self, locked: bool) -> None:
        """Set the lock state.

        Args:
            locked (bool): Desired lock state.
        """
        self.locked = locked

    def get_key_id(self) -> int | None:
        """Get the key identifier required to unlock the object.

        Returns:
            int | None: The required key ID, or None when no key is configured.
        """
        return self.key_id

    def set_key_id(self, key_id: int | None) -> None:
        """Set the key identifier required for unlocking.

        Args:
            key_id (int | None): Key ID for the object that unlocks the Lockable.

        Returns:
            None.
        """
        self.key_id = key_id

    def unlock(self, key_id: int) -> bool:
        """Attempt to unlock this object with a key ID.

        Args:
            key_id (int): Candidate key ID.

        Returns:
            bool: The resulting locked state (False means unlocked).
        """
        if key_id == self.key_id:
            self.locked = False

        return self.locked
