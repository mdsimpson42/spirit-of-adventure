""" A Non-Player Character (NPC) who may be interacted with """

from typing import Any

from source.entities.object import Object
from source.entities.item import Item


class NPC(Object):
    """ A non-player character that the player can interact with. """

    def __init__(self, **params: Any) -> None:
        super().__init__(**params)

        self.greeting = params["greeting"]

        if "reward-phrase" in params:
            self.reward_phrase = params["reward-phrase"]
        else:
            self.reward_phrase = None

        if "post-reward-phrase" in params:
            self.post_reward_phrase = params["post-reward-phrase"]
        else:
            self.post_reward_phrase = None

        if "required-item" in params:
            self.required_item = params["required-item"]
        else:
            self.required_item = None

        if "alt-description" in params:
            self.alt_description = params["alt-description"]
        else:
            self.alt_description = None

        self.reward_item: Item | None

        if "reward" in params:
            self.reward_item = Item(**params["reward"])
            self.has_reward = True
        else:
            self.reward_item = None
            self.has_reward = False

        self.disappears = False
        if "disappears" in params:
            self.disappears = True

    def get_greeting(self) -> str:
        """ The phrase spoken when you interact with them without the required item """
        return f"\n\"{self.greeting},\" says {self.display_name}."

    def get_reward_phrase(self) -> str:
        """ The phrase spoken when you have the required item """
        return f"\n\"{self.reward_phrase},\" says {self.display_name}."

    def get_post_reward_phrase(self) -> str:
        """ The phrase said after the reward has been given """
        return f"\n\"{self.post_reward_phrase},\" says {self.get_name()}."

    def gives_reward(self) -> bool:
        """ Check if the character has a reward to give """
        return self.has_reward

    def get_required_item(self) -> int | None:
        """ The Item required to get the reward """
        return self.required_item

    def has_given_reward(self) -> bool:
        """ Have they given their reward? """
        return self.reward_item is None

    def remove_reward_item(self) -> Item | None:
        """ The Item required to get the reward """
        reward = self.reward_item
        self.reward_item = None
        return reward

    def get_reward_item(self) -> Item:
        """ Get their reward Item """
        reward = self.reward_item
        if reward is None:
            raise ValueError("No reward item available")
        self.reward_item = None
        self.has_reward = False
        return reward

    def get_description(self) -> str:
        """ Get the NPC's description, or alternate description if they have given their reward. """
        if (self.gives_reward() and self.has_given_reward() and self.alt_description):
            return self.alt_description
        return self.description

    def does_disappear(self) -> bool:
        """ Check if the character should disappear after giving you a reward. """
        return self.disappears

    def set_greeting(self, greeting: str) -> None:
        """ Set greeting text. """
        self.greeting = greeting

    def set_reward_phrase(self, reward_phrase: str | None) -> None:
        """ Set reward phrase. """
        self.reward_phrase = reward_phrase

    def set_post_reward_phrase(self, post_reward_phrase: str | None) -> None:
        """ Set post-reward phrase. """
        self.post_reward_phrase = post_reward_phrase

    def set_required_item(self, required_item: int | None) -> None:
        """ Set required item id. """
        self.required_item = required_item

    def get_alt_description(self) -> str | None:
        """ Get alternate description. """
        return self.alt_description

    def set_alt_description(self, alt_description: str | None) -> None:
        """ Set alternate description. """
        self.alt_description = alt_description

    def set_reward_item(self, reward_item: Item | None) -> None:
        """ Set reward item and reward availability state. """
        self.reward_item = reward_item
        self.has_reward = reward_item is not None

    def set_has_reward(self, has_reward: bool) -> None:
        """ Set reward availability. """
        self.has_reward = has_reward

    def set_disappears(self, disappears: bool) -> None:
        """ Set disappear behaviour. """
        self.disappears = disappears
