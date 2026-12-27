import unittest

from source.entities.item import Item
from source.entities.room import Room
from source.player.inventory import Inventory


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.inventory = Inventory()
        self.item = Item(id=1, name="Big Bone", description="")
        self.item.set_alt_names(["bone"])
        self.inventory.add_item(self.item)

    def test_alias_finds_the_same_item_as_name_and_id(self):
        self.assertIs(self.inventory.contains("bone"), self.item)
        self.assertIs(self.inventory.contains("big bone"), self.item)
        self.assertIs(self.inventory.contains(1), self.item)
        self.assertIsNone(self.inventory.contains("big"))

    def test_removing_by_alias_removes_the_item_once(self):
        self.assertIs(self.inventory.remove_item("bone"), self.item)
        self.assertIsNone(self.inventory.contains(1))
        self.assertIsNone(self.inventory.remove_item("big bone"))

    def test_primary_name_takes_precedence_over_an_alias(self):
        other = Item(id=2, name="Bone", description="")
        self.inventory.add_item(other)
        self.assertIs(self.inventory.contains("bone"), other)
        self.assertIs(self.inventory.remove_item("bone"), other)
        self.assertIs(self.inventory.contains("bone"), self.item)

    def test_item_taken_by_alias_does_not_remain_in_room(self):
        room = Room(id=3, name="Hall", description="")
        room.add_item(self.item)
        self.assertIs(room.contains_item("bone"), self.item)
        self.assertIs(room.remove_item("bone"), self.item)
        self.assertIsNone(room.contains_item("big bone"))
