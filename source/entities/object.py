""" The base class for all Objects in the Game World """

class Object:
    """ The base class for all entities """

    def __init__(self, **params):
        self.object_id = params["id"]
        self.display_name = params["name"]
        self.description = params["description"]

        name = params["name"].lower().split(' ')
        if "the" in name:
            name.remove("the")

        self.names = []
        self.names.append(" ".join(name))

        if "alt-names" in params:
            self.names.extend(params["alt-names"])

    def __str__(self):
        return f"{self.names[0]} ({self.description})"

    def get_object_id(self):
        """ Get Object ID """
        return self.object_id

    def get_name(self):
        """ Get Object "Game" Name - i.e. the simplified name used for searching """
        return self.names[0]

    def get_alt_names(self):
        """ Get all object names, including alt-names """
        return self.names

    def get_display_name(self):
        """ Get Object Display Name - the full name that is printed to the console """
        return self.display_name

    def get_description(self):
        """ Get Object Description """
        return self.description
