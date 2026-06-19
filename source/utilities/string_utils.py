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
    wrap_width = MAX_CHARS_PER_LINE + 1

    def wrap_single_line(line: str) -> list[str]:
        """Wrap a single line of text while preserving words where possible."""
        if not line:
            return [""]

        wrapped: list[str] = []
        remaining = line

        while len(remaining) > wrap_width:
            split_index = remaining.rfind(" ", 0, wrap_width + 1)

            if split_index == -1:
                split_index = wrap_width
                wrapped.append(remaining[:split_index])
                remaining = remaining[split_index:]
            else:
                wrapped.append(remaining[:split_index])
                remaining = remaining[split_index + 1:]

        wrapped.append(remaining)
        return wrapped

    output = ""

    for raw_line in text.splitlines(keepends=True):
        line_has_newline = raw_line.endswith("\n")
        line_content = raw_line[:-1] if line_has_newline else raw_line
        wrapped_lines = wrap_single_line(line_content)

        output += "\n".join(wrapped_lines)
        if line_has_newline:
            output += "\n"

    if not text:
        return

    print(output, end='')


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


def print_link(uri, label=None):
    """ Print a clickable link in the terminal."""
    if label is None:
        label = uri
    parameters = ''

    # OSC 8 ; params ; URI ST <name> OSC 8 ;; ST
    escape_mask = '\033]8;{};{}\033\\{}\033]8;;\033\\'

    text_str = f"{escape_mask.format(parameters, uri, label)}\n\n"

    print(Colours.LINK, end='')
    print(text_str, end='')
    print(Colours.ENDC, end='')
