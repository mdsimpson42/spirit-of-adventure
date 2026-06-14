""" Commands the player can use """

from dataclasses import dataclass, field
from enum import Enum
import json

from source.utilities.file_utils import get_resource_path


class Commands(str, Enum):
    """ Player Commands """
    INVALID = "Invalid"
    NONE = "None"
    LOOK_AROUND = "Look Around"
    INVENTORY = "Inventory"
    EXIT = "Exit"
    HELP = "Help"
    NEW_GAME = "New Game"
    COMMANDS = "Commands"
    HINT = "Hint"
    RESTART = "Restart"
    GOALS = "Goals"
    LOCATION = "Location"
    ABOUT = "About"
    WHO_AM_I = "Who am I?"
    LIST_CONNECTIONS = "List Connections"
    LIST_CHARACTERS = "List Characters"
    MOVE = "Move"
    INSPECT = "Inspect"
    TAKE = "Take"
    DROP = "Drop"
    USE = "Use"
    OPEN = "Open"
    UNLOCK = "Unlock"
    TALK = "Talk"


@dataclass(slots=True)
class CommandSpec:
    """Definition for a command and the phrases that map to it."""

    action: Commands
    aliases: tuple[str, ...]
    ignore_words: set[str] = field(default_factory=set)
    target_prepositions: tuple[str, ...] = ()


@dataclass(slots=True)
class ParsedCommand:
    """Normalized player input and the resolved in-game command."""

    command: Commands
    raw_text: str
    normalized_text: str
    matched_alias: str | None = None
    arguments: list[str] = field(default_factory=list)
    target: str | None = None
    secondary_target: str | None = None
    preposition: str | None = None


command_specs: list[CommandSpec] = []
command_aliases: list[tuple[str, CommandSpec]] = []


def normalize_input(input_text: str) -> str:
    """Normalize player input for command matching.

    Args:
        input_text (str): Raw command input entered by the player.

    Returns:
        str: Lower-cased alphanumeric input with normalized spacing.
    """
    filtered_text = ''.join(char for char in input_text if char.isalnum() or char == ' ')
    squashed_text = " ".join(filtered_text.split())
    return squashed_text.lower()


def extract_targets(argument_words: list[str], prepositions: tuple[str, ...],
                    ) -> tuple[str | None, str | None, str | None]:
    """Split command arguments into primary and secondary targets.

    Args:
        argument_words (list[str]): Tokenized argument words after command alias matching.
        prepositions (tuple[str, ...]): Prepositions that divide primary and secondary targets.

    Returns:
        tuple[str | None, str | None, str | None]:
            Primary target, secondary target, and matched preposition.
    """
    if not argument_words:
        return None, None, None

    for index, word in enumerate(argument_words):
        if word in prepositions:
            primary_words = argument_words[:index]
            secondary_words = argument_words[index + 1:]

            primary_target = " ".join(primary_words) if primary_words else None
            secondary_target = " ".join(secondary_words) if secondary_words else None
            return primary_target, secondary_target, word

    return " ".join(argument_words), None, None


def load_commands() -> None:
    """Load command specifications from data/commands.json."""
    with open(get_resource_path("data", "commands.json"), encoding="utf-8") as file:
        commands = json.load(file)

    command_specs.clear()
    command_aliases.clear()

    for command in commands:
        spec = CommandSpec(
            action=Commands(command["action"]),
            aliases=tuple(command["aliases"]),
            ignore_words=set(command.get("ignore", [])),
            target_prepositions=tuple(command.get("target_prepositions", [])),
        )
        command_specs.append(spec)

        for alias in spec.aliases:
            command_aliases.append((alias, spec))

    command_aliases.sort(key=lambda item: (-len(item[0].split()), -len(item[0])))


def parse_command(input_text: str) -> ParsedCommand:
    """Normalize and parse raw player input into a command structure.

    Args:
        input_text (str): Raw command text entered by the player.

    Returns:
        ParsedCommand: Parsed command metadata and target fields.
    """
    normalized_text = normalize_input(input_text)

    if normalized_text == "":
        return ParsedCommand(Commands.NONE, input_text, normalized_text)

    for alias, spec in command_aliases:
        if normalized_text == alias or normalized_text.startswith(alias + " "):
            remaining_text = normalized_text[len(alias):].strip()
            argument_words = remaining_text.split() if remaining_text else []
            filtered_arguments = [word for word in argument_words if word not in spec.ignore_words]
            target, secondary_target, preposition = extract_targets(
                filtered_arguments,
                spec.target_prepositions,
            )

            return ParsedCommand(
                command=spec.action,
                raw_text=input_text,
                normalized_text=normalized_text,
                matched_alias=alias,
                arguments=filtered_arguments,
                target=target,
                secondary_target=secondary_target,
                preposition=preposition,
            )

    return ParsedCommand(Commands.INVALID, input_text, normalized_text)


def get_command(input_text: str) -> Commands:
    """Parse player input and return only the resolved command enum.

    Args:
        input_text (str): Raw command text.

    Returns:
        Commands: Resolved command enum value.
    """
    return parse_command(input_text).command
