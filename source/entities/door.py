""" A Door is a Connection that may be closed or locked """

from source.entities.connection import Connection
from source.entities.lockable import Lockable

class Door(Connection, Lockable):
    """ A Door between two rooms """

    def __init__(self, **params):
        Connection.__init__(self, **params)
        Lockable.__init__(self, **params)
