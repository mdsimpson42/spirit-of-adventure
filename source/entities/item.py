""" A class to represent an Item that the player can interact with """

from source.entities.object import Object

class Item(Object):
    """ An Item """

    def __init__(self, **params):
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

    def is_moveable(self):
        """ Can the Item be picked up? """
        return self.moveable

    def is_destroyed_on_use(self):
        """ Is it a Single-use Item? """
        return self.destroyed_on_use

    def get_use_text(self):
        """ Custom use text for the object. """
        return self.use_text
