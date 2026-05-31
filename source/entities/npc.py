""" A Non-Player Character (NPC) who may be interacted with """

from typing import Any

from source.entities.object import Object
from source.entities.item import Item


class NPC(Object):
    """ A non-player character that the player can interact with. """

    def __init__(self, **params: Any) -> None:
        """Initialize an NPC from serialized world data.

        Args:
            **params (Any): NPC fields including dialogue, reward, and behavior flags.

        Returns:
            None.
        """
        super().__init__(**params)

        self.greeting = params["greeting"]

        if "reward-phrase" in params:
            self.reward_phrase: str | None = params["reward-phrase"]
        else:
            self.reward_phrase = None

        if "post-reward-phrase" in params:
            self.post_reward_phrase = params["post-reward-phrase"]
        else:
            self.post_reward_phrase = None

        if "required-item" in params:
            self.required_item_id: int | None = params["required-item"]
        else:
            self.required_item_id = None

        if "alt-description" in params:
            self.alt_description: str | None = params["alt-description"]
        else:
            self.alt_description = None

        if "reward" in params:
            self.reward_item: Item | None = Item(**params["reward"])
            self.has_reward: bool = True
        else:
            self.reward_item = None
            self.has_reward = False

        self.disappears: bool = False
        if "disappears" in params:
            self.disappears = True

    def get_greeting(self) -> str:
        """Get the greeting spoken when no trade occurs.

        Returns:
            str: Rendered greeting line.
        """
        return f"\n\"{self.greeting},\" says {self.display_name}."

    def get_reward_phrase(self) -> str:
        """Get the phrase spoken during a successful reward exchange.

        Returns:
            str: Rendered reward phrase.
        """
        return f"\n\"{self.reward_phrase},\" says {self.display_name}."

    def get_post_reward_phrase(self) -> str:
        """Get the phrase spoken after the reward has already been given.

        Returns:
            str: Rendered post-reward phrase.
        """
        return f"\n\"{self.post_reward_phrase},\" says {self.get_name()}."

    def gives_reward(self) -> bool:
        """Check whether this NPC can give a reward.

        Returns:
            bool: True if the NPC has a reward mechanic configured.
        """
        return self.has_reward

    def get_required_item(self) -> int | None:
        """Get the required item ID for receiving a reward.

        Returns:
            int | None: Required item ID, or None if no item is required.
        """
        return self.required_item_id

    def has_given_reward(self) -> bool:
        """Check whether this NPC has already given its reward.

        Returns:
            bool: True when reward item is no longer available.
        """
        return self.reward_item is None

    def remove_reward_item(self) -> Item | None:
        """Remove and return the current reward item.

        Returns:
            Item | None: Reward item if present, otherwise None.
        """
        reward = self.reward_item
        self.reward_item = None
        return reward

    def get_reward_item(self) -> Item:
        """Get and consume the reward item.

        Returns:
            Item: The reward item.

        Raises:
            ValueError: If no reward item is available.
        """
        reward = self.reward_item
        if reward is None:
            raise ValueError("No reward item available")
        self.reward_item = None
        self.has_reward = False
        return reward

    def get_description(self) -> str:
        """Get the current NPC description.

        Returns:
            str: Alternate description after reward completion, else default description.
        """
        if (self.gives_reward() and self.has_given_reward() and self.alt_description):
            return self.alt_description
        return self.description

    def does_disappear(self) -> bool:
        """Check whether the NPC should disappear after rewarding the player.

        Returns:
            bool: True if the NPC disappears after reward exchange.
        """
        return self.disappears

    def set_greeting(self, greeting: str) -> None:
        """Set the default greeting text.

        Args:
            greeting (str): Dialogue line for normal interactions.

        Returns:
            None.
        """
        self.greeting = greeting

    def set_reward_phrase(self, reward_phrase: str | None) -> None:
        """Set the phrase spoken when receiving the required item.

        Args:
            reward_phrase (str | None): Reward dialogue, or None to clear.

        Returns:
            None.
        """
        self.reward_phrase = reward_phrase

    def set_post_reward_phrase(self, post_reward_phrase: str | None) -> None:
        """Set dialogue used after the reward has been claimed.

        Args:
            post_reward_phrase (str | None): Follow-up dialogue, or None to clear.

        Returns:
            None.
        """
        self.post_reward_phrase = post_reward_phrase

    def set_required_item(self, required_item: int | None) -> None:
        """Set the required item ID for reward exchange.

        Args:
            required_item (int | None): Item ID required by this NPC, or None.

        Returns:
            None.
        """
        self.required_item_id = required_item

    def get_alt_description(self) -> str | None:
        """Get alternate description text used after reward completion.

        Args:
            None.

        Returns:
            str | None: Alternate description, or None if unset.
        """
        return self.alt_description

    def set_alt_description(self, alt_description: str | None) -> None:
        """Set alternate description text.

        Args:
            alt_description (str | None): Replacement post-reward description, or None.

        Returns:
            None.
        """
        self.alt_description = alt_description

    def set_reward_item(self, reward_item: Item | None) -> None:
        """Set reward item and synchronize availability state.

        Args:
            reward_item (Item | None): New reward item, or None.

        Returns:
            None.
        """
        self.reward_item = reward_item
        self.has_reward = reward_item is not None

    def set_has_reward(self, has_reward: bool) -> None:
        """Set reward availability flag.

        Args:
            has_reward (bool): Whether this NPC should be considered reward-capable.

        Returns:
            None.
        """
        self.has_reward = has_reward

    def set_disappears(self, disappears: bool) -> None:
        """Set whether the NPC disappears after reward exchange.

        Args:
            disappears (bool): Disappearance behavior flag.

        Returns:
            None.
        """
        self.disappears = disappears
