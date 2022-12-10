""" The base class for all Objects in the Game World """

class Object:
    """ The base class for all entities """

    def __init__(self, **params):
        self.object_id = params["id"]
        self.name = params["name"]
        self.description = params["description"]

    def __str__(self):
        return f"{self.name} ({self.description})"

    def get_object_id(self):
        """ Get Object ID """
        return self.object_id

    def get_name(self):
        """ Get Object Name """
        return self.name

    def get_description(self):
        """ Get Object Description """
        return self.description
