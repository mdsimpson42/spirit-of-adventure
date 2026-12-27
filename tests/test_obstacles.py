"""Exercise hidden objects through the normal game loop and command parser."""

from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from source.game.game_engine import GameEngine
from source.utilities.game_file_validator import validate_world


WORLD = Path(__file__).resolve().parent / "fixtures" / "hidden-objects.json"


def play(*commands: str) -> tuple[GameEngine, str]:
    """Play a fresh copy of the test world and return the final state and transcript."""
    engine = GameEngine()
    output = StringIO()
    with patch("builtins.input", side_effect=[*commands, "quit", "yes"]), redirect_stdout(output):
        engine.run(str(WORLD))
    return engine, output.getvalue()


class ObstacleTests(unittest.TestCase):
    """An obstacle hides its target until moved, independently of pickup and locks."""

    def test_hidden_connections_cannot_be_found_or_used_from_either_side(self):
        engine, output = play(
            "look around", "where can I go?", "inspect shelf", "take bookshelf",
            "inspect secret door", "inspect panel", "inspect north", "open panel",
            "unlock secret door", "use key", "move north", "look down", "open hatch", "go down",
            "walk east", "look around", "inspect south", "open secret door", "go south",
        )
        self.assertIn("Bookshelf", output)
        self.assertIn("scratches", output)
        self.assertIn("Rug", output)
        self.assertIn("You cannot pick up the bookshelf", output)
        self.assertIn("There is no panel nearby", output)
        self.assertIn("There is no hatch nearby", output)
        self.assertIn("You cannot use the key here", output)
        for direction in ("north", "down", "south"):
            self.assertIn(f"You cannot go {direction}", output)
        for text in ("Secret Door", "Trap Door", "brass lock", "iron hinges"):
            self.assertNotIn(text, output)
        self.assertIsNotNone(engine.game_world.get_inventory().contains("key"))
        self.assertEqual(engine.game_world.get_current_room().get_name(), "study")

    def test_moving_bookshelf_reveals_one_locked_door_for_both_rooms(self):
        engine, output = play(
            "Move the shelf!", "inspect panel", "open panel", "move north", "go south",
            "push bookshelf", "where can I go?", "inspect secret door",
        )
        self.assertEqual(output.count("revealing the Secret Door"), 1)
        self.assertIn("It is locked", output)
        self.assertIn("You move north through the Secret Door", output)
        self.assertIn("You move south through the Secret Door", output)
        self.assertIn("already been moved aside", output)
        self.assertEqual(output.count("- To the north is the Secret Door"), 1)
        self.assertIn("It leads to Study", output)
        self.assertNotIn("Trap Door", output)
        self.assertIsNone(engine.game_world.get_inventory().contains("key"))

    def test_travel_and_moving_objects_are_distinct(self):
        engine, output = play("go rug", "walk bookshelf", "push east", "move desk", "move down")
        self.assertNotIn("revealing", output)
        self.assertIn("You cannot move the desk aside", output)
        self.assertIn("You cannot go down", output)
        self.assertEqual(engine.game_world.get_current_room().get_name(), "library")

    def test_rug_reveals_vertical_connection(self):
        engine, output = play(
            "push the rug", "open hatch", "go down", "move up", "move rug", "move down",
        )
        self.assertEqual(output.count("revealing the Trap Door"), 1)
        self.assertIn("You open the hatch", output)
        self.assertIn("You move down through the Trap Door", output)
        self.assertIn("You move up through the Trap Door", output)
        self.assertIn("already been moved aside", output)
        self.assertEqual(engine.game_world.get_current_room().get_name(), "cellar")

    def test_restart_hides_the_exit_and_previously_collected_item_again(self):
        engine, output = play("move rug", "move vase", "take coin", "restart", "yes", "move down")
        self.assertIn("You pick up the Gold Coin", output)
        self.assertIn("You cannot go down", output)
        self.assertIsNone(engine.game_world.get_inventory().contains("gold coin"))
        self.assertIsNone(engine.game_world.get_current_room().contains_item("coin"))

    def test_revealed_items_and_containers_can_be_used_once_found(self):
        engine, output = play(
            "look around", "inspect coin", "take gold coin", "open safe", "take letter",
            "move painting", "open safe", "take letter", "move vase", "take coin",
            "push vase", "take coin", "take desk",
        )
        before = output.split("You move the Painting")[0]
        self.assertNotIn("Gold Coin", before)
        self.assertNotIn("Safe", before)
        self.assertIn("There is no coin nearby", before)
        self.assertIn("There is no gold coin nearby", before)
        self.assertIn("There is no safe nearby", before)
        self.assertIn("There is no letter nearby", before)
        self.assertEqual(output.count("You pick up the Gold Coin"), 1)
        self.assertIn("You cannot pick up the desk", output)
        self.assertIsNotNone(engine.game_world.get_inventory().contains("letter"))
        self.assertIsNotNone(engine.game_world.get_inventory().contains("gold coin"))
        self.assertIsNone(engine.game_world.get_current_room().contains_item("coin"))

    def test_obstacle_ids_are_unique_and_cannot_be_used_as_keys(self):
        world = json.loads(WORLD.read_text(encoding="utf-8"))
        self.assertEqual(validate_world(world), [])
        door, hatch = world["connections"][:2]
        door["key-id"] = door["hidden-by"]["id"]
        hatch["hidden-by"]["id"] = door["hidden-by"]["id"]
        errors = validate_world(world)
        self.assertIn("Duplicate obstacle id: 8", errors)
        self.assertIn("Connection id 1 references unknown key-id item: 8", errors)

        hatch["hidden-by"]["id"] = world["inventory"][0]["id"]
        self.assertTrue(any("Obstacle id 1" in error for error in validate_world(world)))
