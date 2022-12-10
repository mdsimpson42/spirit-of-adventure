""" A goal that the player must achieve in the game """

from source.entities.object import Object

class Goal(Object):
    """ A Goal that the player must achieve. """

    def __init__(self, **params):
        super().__init__(**params)

        self.complete = False

        if params["wins_game"] is not None:
            self.wins_game = params["wins_game"]
        else:
            self.wins_game = False

        if params["room_id"] is not None:
            self.room_id = params["room_id"]
        else:
            self.room_id = -1

        if params["item_id"] is not None:
            self.item_id = params["item_id"]
        else:
            self.item_id = -1

    def is_complete(self):
        """ Has the goal been completed? """
        return self.complete

    def set_complete(self):
        """ Mark goal as completed. """
        self.complete = True

    def wins_the_game(self):
        """ Does beating the goal win the game? """
        return self.wins_game

    def get_room_id(self):
        """ Get Room ID required to beat the goal. """
        return self.get_room_id

    def get_item_id(self):
        """ Get Item ID required to beat the goal. """
        return self.get_item_id
