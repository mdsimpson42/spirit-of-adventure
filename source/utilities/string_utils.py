""" Useful methods for manipulating strings """

MAX_CHARS_PER_LINE = 70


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

    Returns:
        None.
    """
    num_chars = len(text)

    if num_chars <= MAX_CHARS_PER_LINE:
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
