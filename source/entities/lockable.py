""" Test """

from source.entities.openable import Openable

class Lockable(Openable):
    """ Test """
    def __init__(self, **params):
        Openable.__init__(self, **params)

        self.locked = params["locked"]
        self.key_id = params["key_id"]

    def is_locked(self):
        """ Test """
        return self.locked

    def get_key_id(self):
        """ Test """
        return self.key_id

    def unlock(self, key_id):
        """ Test """
        if key_id == self.key_id:
            self.locked = False

        return self.locked
