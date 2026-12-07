import unittest
from dataclasses import replace

from catalog.catalog import Catalog
from catalog.errors import (
    DuplicateIdError,
    InvalidClassroomError,
    NotFoundClassroomError,
)
from catalog.models import Classroom


class TestCatalog(unittest.TestCase):
    def setUp(self):
        self.catalog = Catalog()
        self.room = Classroom("a-1", "B-221", "lecture", 1990, 30, True)
        self.other = Classroom("a-2", "C-102", "seminar", 2000, 20, False)

    def test_room(self):
        self.assertEqual(self.room.capacity, 30)
        with self.assertRaises(InvalidClassroomError):
            Classroom("a-3", "D-103", "lecture", 1990, 0, False)

    def test_add_remove(self):
        self.catalog.add(self.room)
        self.assertEqual(self.catalog.get("a-1"), self.room)
        self.assertEqual(len(self.catalog), 1)
        self.assertIn("a-1", self.catalog)

        self.catalog.remove("a-1")
        self.assertNotIn("a-1", self.catalog)
        self.assertEqual(len(self.catalog), 0)

        with self.assertRaises(NotFoundClassroomError):
            self.catalog.remove("a-1")

    def test_duplicate(self):
        self.catalog.add(self.room)
        with self.assertRaises(DuplicateIdError):
            self.catalog.add(self.room)

    def test_search(self):
        self.catalog.add(self.room)
        self.catalog.add(self.other)

        self.assertEqual(self.catalog.find_by_category("lecture"), [self.room])
        self.assertEqual(self.catalog.find_by_name("b-22"), [self.room])

    def test_order(self):
        self.catalog.add(self.other)
        self.catalog.add(self.room)

        self.assertEqual(list(self.catalog), [self.other, self.room])
        self.assertEqual(list(self.catalog), [self.other, self.room])

    def test_bad_title(self):
        with self.assertRaises(InvalidClassroomError):
            replace(self.room, title=" ")

    def test_bad_projector(self):
        with self.assertRaises(InvalidClassroomError):
            replace(self.room, has_projector="true")

    def test_bad_year(self):
        with self.assertRaises(InvalidClassroomError):
            replace(self.room, year=0)

    def test_missing(self):
        with self.assertRaises(NotFoundClassroomError):
            self.catalog.get("missing")

    def test_no_match(self):
        self.catalog.add(self.room)
        self.assertEqual(self.catalog.find_by_name("Z-999"), [])
        self.assertEqual(self.catalog.find_by_category("seminar"), [])

    def test_search_list(self):
        self.catalog.add(self.room)

        self.catalog.find_by_name("b-22").clear()
        self.catalog.find_by_category("lecture").clear()

        self.assertEqual(list(self.catalog), [self.room])
