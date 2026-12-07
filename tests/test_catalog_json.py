import json
import unittest
from dataclasses import asdict
from pathlib import Path
from tempfile import TemporaryDirectory

from catalog.catalog import Catalog
from catalog.errors import CorruptedFileError, WrongFormatError
from catalog.models import Classroom


class TestCatalog(unittest.TestCase):
    def setUp(self):
        self.room = Classroom("a-1", "B-221", "lecture", 1990, 30, True)
        self.catalog = Catalog()
        self.catalog.add(self.room)

    def test_json(self):
        with TemporaryDirectory() as folder:
            path = str(Path(folder) / "rooms.json")
            self.catalog.save(path)

            other = Catalog()
            other.load(path)

            self.assertEqual(list(other), [self.room])

    def test_bad_room(self):
        good = asdict(self.room)
        good["id"] = "a-2"
        bad = dict(good, id="a-3", capacity=0)

        with TemporaryDirectory() as folder:
            path = Path(folder) / "rooms.json"
            path.write_text(
                json.dumps(
                    {
                        "format_version": 1,
                        "rooms": [good, bad],
                    }
                ),
                encoding="utf-8",
            )

            with self.assertRaises(CorruptedFileError):
                self.catalog.load(str(path))

        self.assertEqual(list(self.catalog), [self.room])

    def test_bad_version(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "rooms.json"
            path.write_text('{"format_version": 2, "rooms": []}', encoding="utf-8")

            with self.assertRaises(WrongFormatError):
                self.catalog.load(str(path))

    def test_bad_json(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "rooms.json"
            path.write_text('{"rooms": [', encoding="utf-8")

            with self.assertRaises(CorruptedFileError):
                self.catalog.load(str(path))

    def test_empty(self):
        with TemporaryDirectory() as folder:
            path = str(Path(folder) / "rooms.json")
            Catalog().save(path)
            self.catalog.load(path)

        self.assertEqual(len(self.catalog), 0)

    def test_no_rooms(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "rooms.json"
            path.write_text('{"format_version": 1}', encoding="utf-8")

            with self.assertRaises(CorruptedFileError):
                self.catalog.load(str(path))

    def test_version_type(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "rooms.json"
            path.write_text('{"format_version": true, "rooms": []}', encoding="utf-8")

            with self.assertRaises(CorruptedFileError):
                self.catalog.load(str(path))

    def test_repeat_id(self):
        room = asdict(self.room)
        data = {"format_version": 1, "rooms": [room, room]}

        with TemporaryDirectory() as folder:
            path = Path(folder) / "rooms.json"
            path.write_text(json.dumps(data), encoding="utf-8")

            with self.assertRaises(CorruptedFileError):
                self.catalog.load(str(path))
