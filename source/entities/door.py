""" Test """

from source.entities.connection import Connection
from source.entities.lockable import Lockable

class Door(Connection, Lockable):
    """ Test """
    def __init__(self, **params):
        Connection.__init__(self, **params)
        Lockable.__init__(self, **params)
