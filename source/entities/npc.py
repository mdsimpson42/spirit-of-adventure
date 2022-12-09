""" Test """

from source.entities.object import Object
#from source.entities.item import Item

class NPC(Object):
    """ Test """
    def __init__(self, **params):
        Object.__init__(self, **params)

        self.phrase_one = params["phrase_one"]
        self.phrase_two = params["phrase_two"]
        self.phrase_three = params["phrase_three"]
        self.required_item = params["required_item"]
        self.reward = params["reward"]

    def get_phrase_one(self):
        """ Test """
        return self.phrase_one

    def get_phrase_two(self):
        """ Test """
        return self.phrase_two

    def get_phrase_three(self):
        """ Test """
        return self.phrase_three

    def has_reward_item(self):
        """ Check if the character has a reward to give """
        return self.reward is not None

    def get_required_item(self):
        """ Test """
        return self.required_item

    def has_given_reward(self):
        """ Test """
        return self.reward is not None

    def get_reward_item(self):
        """ Test """
        reward = self.reward
        self.reward = None
        return reward
