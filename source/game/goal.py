""" A goal that the player must achieve in the game """

from typing import Any

from source.entities.object import Object
from source.utilities.string_utils import print_line


class Goal(Object):
    """ A Goal that the player must achieve. """

    def __init__(self, **params: Any) -> None:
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

    def get_goal_id(self) -> int:
        """ Get goal ID """
        return self.goal_id

    def is_complete(self) -> bool:
        """ Has the goal been completed? """
        return self.complete

    def set_complete(self) -> None:
        """ Mark goal as completed. """
        if self.result == "win":
            status = "Goal Achieved"
        elif self.result == "fail":
            status = "Goal Failed"
        else:
            status = "Goal Achieved"

        print_line(f"\n>>> {status}: {self.completed_text}\n")
        self.complete = True

    def ends_the_game(self) -> bool:
        """ Does beating the goal end the game? """
        return self.result != "continue"

    def get_result(self) -> str:
        """ What happens when you achieve this goal """
        return self.result

    def get_room_id(self) -> int:
        """ Get Room ID required to beat the goal. """
        return self.room_id

    def get_item_id(self) -> int:
        """ Get Item ID required to beat the goal. """
        return self.item_id

    def get_completed_text(self) -> str:
        """ Get completed goal text. """
        return self.completed_text

    def set_completed_text(self, completed_text: str) -> None:
        """ Set completed goal text. """
        self.completed_text = completed_text

    def set_result(self, result: str) -> None:
        """ Set goal result behaviour. """
        self.result = result

    def set_room_id(self, room_id: int) -> None:
        """ Set room requirement id. """
        self.room_id = room_id

    def set_item_id(self, item_id: int) -> None:
        """ Set item requirement id. """
        self.item_id = item_id

    def set_complete_status(self, complete: bool) -> None:
        """ Set goal completion state. """
        self.complete = complete
