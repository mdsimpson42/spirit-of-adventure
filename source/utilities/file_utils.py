""" Useful methods for working with data files """

from pathlib import Path
import sys

from source.utilities.string_utils import MAX_CHARS_PER_LINE, print_line


def get_resource_path(*parts: str) -> str:
    """Build an absolute path to a bundled or local project resource."""
    if getattr(sys, "frozen", False):
        exe_candidate = Path(sys.executable).resolve().parent.joinpath(*parts)
        if exe_candidate.exists():
            return str(exe_candidate)

    meipass = getattr(sys, "_MEIPASS", None)
    if getattr(sys, "frozen", False) and meipass is not None:
        bundle_candidate = Path(meipass).joinpath(*parts)
        if bundle_candidate.exists():
            return str(bundle_candidate)

        base_path = Path(meipass)
    else:
        base_path = Path(__file__).resolve().parents[2]

    return str(base_path.joinpath(*parts))


def print_file(filename: str) -> None:
    """Load a data file and print its contents.

    Args:
        filename (str): Name of the file in the data directory.
    """

    padding = round((MAX_CHARS_PER_LINE - 65) / 2)

    print("")
    with open(get_resource_path("data", filename), encoding="utf-8") as file:
        lines = file.readlines()
        for line in lines:
            print_line(" " * padding + line.rstrip() + "\n")
    print("")


def load_file(filename: str) -> list[str]:
    """Load a data file and return its contents as a list of lines.

    Args:
        filename (str): Name of the file in the data directory.

    Returns:
        list[str]: List of lines from the file.
    """

    with open(get_resource_path("data", filename), encoding="utf-8") as file:
        return file.read().splitlines()
