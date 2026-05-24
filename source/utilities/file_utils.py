""" Useful methods for working with data files """

from source.utilities.string_utils import print_line


def print_file(filename: str) -> None:
    """ Load a file and print it to the screen"""
    print("")
    with open("./data/" + filename, encoding="utf-8") as file:
        lines = file.readlines()
        for line in lines:
            print_line(line)
    print("")
