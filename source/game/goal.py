""" A goal that the player must achieve in the game """

from source.entities.object import Object
from source.utilities.string_utils import print_line

class Goal(Object):
    """ A Goal that the player must achieve. """

    def __init__(self, **params):
        super().__init__(**params)

        self.goal_id = params["id"]
        self.complete = False
        self.completed_text = params["completed-text"]

        if "result" in params:
            self.result = params["result"]
        else:
            self.result = "continue"

        if "room-id" in params:
            self.room_id = params["room-id"]
        else:
            self.room_id = -1

        if "item-id" in params:
            self.item_id = params["item-id"]
        else:
            self.item_id = -1

    def get_goal_id(self):
        """ Get goal ID """
        return self.goal_id

    def is_complete(self):
        """ Has the goal been completed? """
        return self.complete

    def set_complete(self):
        """ Mark goal as completed. """
        if self.result == "win":
            status = "Goal Achieved"
        elif self.result == "fail":
            status = "Goal Failed"
        else:
            status = "Goal Achieved"

        print_line(f"\n>>> {status}: {self.completed_text}\n")
        self.complete = True

    def ends_the_game(self):
        """ Does beating the goal end the game? """
        return self.result != "continue"

    def get_result(self):
        """ What happens when you achieve this goal """
        return self.result

    def get_room_id(self):
        """ Get Room ID required to beat the goal. """
        return self.room_id

    def get_item_id(self):
        """ Get Item ID required to beat the goal. """
        return self.item_id
