""" A goal that the player must achieve in the game """

from typing import Any

from source.entities.object import Object
from source.utilities.string_utils import print_error, print_success


class Goal(Object):
    """ A Goal that the player must achieve. """

    def __init__(self, **params: Any) -> None:
        """Initialize a goal from serialized world data.

        Args:
            **params (Any): Goal fields such as completion requirements and result type.
        """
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
        """Get this goal's ID.

        Returns:
            int: Goal identifier.
        """
        return self.goal_id

    def is_complete(self) -> bool:
        """Check if the goal has been completed.

        Returns:
            bool: True if complete.
        """
        return self.complete

    def set_complete(self) -> None:
        """Mark the goal as complete and print status text."""
        if self.result == "win":
            print_success(f"\n>>> Game Complete: {self.completed_text}")
        elif self.result == "fail":
            print_error(f"\n>>> Game Over: {self.completed_text}")
        else:
            print_success(f"\n>>> Goal Complete: {self.completed_text}")

        self.complete = True

    def ends_the_game(self) -> bool:
        """Determine whether completing this goal ends the game.
        Returns:
            bool: True if result is not "continue".
        """
        return self.result != "continue"

    def get_result(self) -> str:
        """Get the result state produced by this goal.

        Returns:
            str: Goal outcome keyword.
        """
        return self.result

    def get_room_id(self) -> int:
        """Get required room ID for this goal.

        Returns:
            int: Required room ID, or -1 if not room-based.
        """
        return self.room_id

    def get_item_id(self) -> int:
        """Get required item ID for this goal.

        Returns:
            int: Required item ID, or -1 if not item-based.
        """
        return self.item_id

    def get_completed_text(self) -> str:
        """Get the completion message text.

        Returns:
            str: Message printed when the goal completes.
        """
        return self.completed_text

    def set_completed_text(self, completed_text: str) -> None:
        """Set the completion message text.

        Args:
            completed_text (str): New completion message.
        """
        self.completed_text = completed_text

    def set_result(self, result: str) -> None:
        """Set the goal result behavior.

        Args:
            result (str): Outcome keyword such as continue, win, or fail.
        """
        self.result = result

    def set_room_id(self, room_id: int) -> None:
        """Set the required room ID.

        Args:
            room_id (int): Required room identifier.
        """
        self.room_id = room_id

    def set_item_id(self, item_id: int) -> None:
        """Set the required item ID.

        Args:
            item_id (int): Required item identifier.
        """
        self.item_id = item_id

    def set_complete_status(self, complete: bool) -> None:
        """Set goal completion state directly.

        Args:
            complete (bool): Completion flag.
        """
        self.complete = complete
