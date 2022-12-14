""" A Lockable is an object (such as a Container or Door) that is opened with a key """

from source.entities.openable import Openable

class Lockable(Openable):
    """ A Lockable Object """

    def __init__(self, **params):
        super().__init__(**params)

        if "locked" in params:
            self.locked = params["locked"]
        else:
            self.locked = False

        if "key_id" in params:
            self.key_id = params["key_id"]
            self.locked = True
        else:
            self.key_id = False

    def is_locked(self):
        """ Check if the Lockable is locked """
        return self.locked

    def get_key_id(self):
        """ Get the Key ID required to open the Lockable """
        return self.key_id

    def unlock(self, key_id):
        """ Attempt to unlock the Lockable with the key """
        if key_id == self.key_id:
            self.locked = False

        return self.locked
