""" Useful methods for manipulating strings """

import re
from pyfiglet import Figlet

from source.game.colours import Colours


MAX_CHARS_PER_LINE = 100


def repl_func(match):
    """ Convert the first character of a string to lowercase. """
    return match.group(1).lower()


def lower_first(text: str) -> str:
    """ Convert the first character of a string to lowercase.

    Args:
        text (str): Input string to convert.

    Returns:
        str: Input string with the first character converted to lowercase.
    """
    return re.sub(r'^(.)', repl_func, text)


def string_to_int(text: str) -> bool:
    """Check whether a string can be parsed as an integer.

    Args:
        text (str): Input string to evaluate.

    Returns:
        bool: True if conversion to int succeeds, otherwise False.
    """
    try:
        int(text)
        return True
    except ValueError:
        return False


def get_opposite(direction: str) -> str | None:
    """Get the opposite cardinal or vertical direction.

    Args:
        direction (str): Direction keyword.

    Returns:
        str | None: Opposite direction if known, otherwise None.
    """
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

    return result


def print_line(text: str) -> None:
    """Print text with wrapping at the configured line length.

    Args:
        text (str): Text to print.
    """

    num_chars = len(text)

    if num_chars <= MAX_CHARS_PER_LINE+1:
        print(text, end='')
    else:
        text_str = text
        string_end = False
        start_index = 0

        while not string_end:
            substring_length = MAX_CHARS_PER_LINE
            end_index = start_index + MAX_CHARS_PER_LINE

            if end_index > num_chars:
                end_index = num_chars
                string_end = True
            else:
                while (end_index > 0 and text_str[end_index] != ' '
                        and text_str[end_index] != '\n'):
                    end_index -= 1
                    substring_length -= 1

                if end_index == 0:
                    string_end = True
                    print(text_str)

                end_index += 1
                substring_length += 1

            substring = text_str[start_index:start_index+substring_length]

            if string_end:
                print(substring, end='')
            else:
                print(substring)

            start_index = end_index


def print_hint(text: str) -> None:
    """Print a hint message with the appropriate formatting.

    Args:
        text (str): Hint text to print.
    """
    print(Colours.HINT, end='')
    print_line(text + "\n")
    print(Colours.ENDC, end='')


def print_error(text: str) -> None:
    """Print an error message with the appropriate formatting.

    Args:
        text (str): Error text to print.
    """
    print(Colours.ERROR, end='')
    print_line(text + "\n")
    print(Colours.ENDC, end='')


def print_success(text: str) -> None:
    """Print a success message with the appropriate formatting.

    Args:
        text (str): Success text to print.
    """
    print(Colours.SUCCESS, end='')
    print_line(text + "\n")
    print(Colours.ENDC, end='')


def print_input(text: str, end: str = "\n") -> None:
    """Print an input prompt with the appropriate formatting.

    Args:
        text (str): Input prompt text to print.
        end (str): String appended after the last value, default a newline.
    """
    print(Colours.INPUT, end='')
    print(text, end=end)
    print(Colours.ENDC, end='')


def print_chars(char: str) -> None:
    """Print a line of the specified character across the width of the console.

    Args:
        char (str): Character to print.
    """
    print(f"\n{char * MAX_CHARS_PER_LINE}\n")


def print_centered(text: str) -> None:
    """Print text centered across the width of the console.

    Args:
        text (str): Text to print.
    """
    padding = round((MAX_CHARS_PER_LINE - len(text)) / 2)
    print(" " * padding + text)


def print_ascii_art(text: str, font: str = "slant", centered: bool = False) -> None:
    """Print text in a figlet font.

    Args:
        text (str): Text to print.
        font (str): Figlet font to use, default is "slant".
        centered (bool): Whether to center the text, default is False.
    """
    f = Figlet(font=font)
    rendered_text = f.renderText(text)
    if centered:
        lines = rendered_text.split('\n')
        # max_line_length = max(len(line) for line in lines)

        for line in lines:
            centered_lines: str = " " * ((MAX_CHARS_PER_LINE - len(line)) // 2) + line
            print(centered_lines)
    else:
        print(rendered_text)
