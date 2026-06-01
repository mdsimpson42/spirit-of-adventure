""" Useful methods for working with data files """

from source.utilities.string_utils import print_line


def print_file(filename: str) -> None:
    """Load a data file and print its contents.

    Args:
        filename (str): Name of the file in the data directory.

    Returns:
        None.
    """
    print("")
    with open("./data/" + filename, encoding="utf-8") as file:
        lines = file.readlines()
        for line in lines:
            print_line(line)
    print("")
