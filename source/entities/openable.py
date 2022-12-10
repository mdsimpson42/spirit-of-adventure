""" An object that can be openend (but which does not require a key) """

from source.entities.object import Object

class Openable(Object):
    """ A class to represent an object that can be opened """

    def __init__(self, **params):
        super().__init__(**params)

        if "open" in params:
            self.open = params["open"]
        else:
            self.open = False

    def is_open(self):
        """ Is the object open? """
        return self.open

    def set_open(self):
        """ Open the object """
        self.open = True
