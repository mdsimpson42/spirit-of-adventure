""" Useful methods for manipulating strings """

def string_to_int(text):
    """ Test if a string can be converted to an int """
    try:
        int(text)
        return True
    except ValueError:
        return False

def get_opposite(direction):
    """ Get the opposite of a direction """
    result = None
    if direction == "north":
        result = "south"
    elif direction == "south":
        result = "north"
    elif direction == "east":
        result = "west"
    elif direction == "west":
        result = "east"
    elif direction == "up":
        result = "down"
    elif direction == "down":
        result = "up"
    else:
        result = None

    return result
