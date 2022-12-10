""" A Non-Player Character (NPC) who may be interacted with """

from source.entities.object import Object
#from source.entities.item import Item

class NPC(Object):
    """ Test """

    def __init__(self, **params):
        super().__init__(**params)

        self.phrase_one = params["phrase_one"]
        self.phrase_two = params["phrase_two"]
        self.phrase_three = params["phrase_three"]

        self.required_item = params["required_item"]
        self.reward = params["reward"]

    def get_phrase_one(self):
        """ The phrase spoken when you interact with them without the required item """
        return self.phrase_one

    def get_phrase_two(self):
        """ The phrase spoken when you have the required item """
        return self.phrase_two

    def get_phrase_three(self):
        """ The phrase said after the reward has been given """
        return self.phrase_three

    def has_reward_item(self):
        """ Check if the character has a reward to give """
        return self.reward is not None

    def get_required_item(self):
        """ The Item required to get the reward """
        return self.required_item

    def has_given_reward(self):
        """ Have they given their reward? """
        return self.reward is not None

    def get_reward_item(self):
        """ Get their reward Item """
        reward = self.reward
        self.reward = None
        return reward
