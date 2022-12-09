""" Test """

from source.entities.object import Object


class Connection(Object):
    """ Test """

    def __init__(self, **params):
        super().__init__(**params)

        self.destination = params["destination"]

    def get_destination(self):
        """ object_id """
        return self.destination
