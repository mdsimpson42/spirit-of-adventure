""" A list of different colours used for different text elements within the game engine. """

from dataclasses import dataclass

ESC = "\033["  # Escape sequence prefix for ANSI codes


@dataclass(slots=True)
class Colours:
    """ A class containing different colours used for different text elements within the game engine. """
    EMPHASIS = ESC + "1m"  # Bold text for emphasis
    INPUT = ESC + "37;1m"  # Grey colour for player input
    HINT = ESC + "34;1;1m"  # Blue and italic colour for hints
    ERROR = ESC + "91m"  # Red colour for error messages
    SUCCESS = ESC + "92m"  # Green colour for success messages
    LINK = ESC + "4;36m"  # Cyan colour for hyperlinks
    ENDC = ESC + "0m"  # Reset colour to default after using a colour
