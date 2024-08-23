""" A Non-Player Character (NPC) who may be interacted with """

from source.entities.object import Object
from source.entities.item import Item

class NPC(Object):
    """ Test """

    def __init__(self, **params):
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

        if "reward" in params:
            self.reward_item = Item(**params["reward"])
            self.has_reward = True
        else:
            self.reward_item = None
            self.has_reward = False

        self.disappears = False
        if "disappears" in params:
            self.disappears = True

    def get_greeting(self):
        """ The phrase spoken when you interact with them without the required item """
        return f"\n\"{self.greeting},\" says {self.display_name}."

    def get_reward_phrase(self):
        """ The phrase spoken when you have the required item """
        return f"\n\"{self.reward_phrase},\" says {self.display_name}."

    def get_post_reward_phrase(self):
        """ The phrase said after the reward has been given """
        return f"\n\"{self.post_reward_phrase},\" says {self.get_name()}."

    def gives_reward(self):
        """ Check if the character has a reward to give """
        return self.has_reward

    def get_required_item(self):
        """ The Item required to get the reward """
        return self.required_item

    def has_given_reward(self):
        """ Have they given their reward? """
        return self.reward_item is None

    def remove_reward_item(self):
        """ The Item required to get the reward """
        reward = self.reward_item
        self.reward_item = None
        return reward

    def get_reward_item(self):
        """ Get their reward Item """
        reward: Item = self.reward_item
        self.reward_item = None
        self.has_reward = False
        return reward

    def get_description(self):
        if (self.gives_reward() and self.has_given_reward() and self.alt_description):
            return self.alt_description
        return self.description

    def does_disappear(self):
        """ Check if the character should disappear after giving you a reward. """
        return self.disappears
