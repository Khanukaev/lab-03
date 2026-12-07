import json
from dataclasses import asdict

from .errors import (
    CorruptedFileError,
    DuplicateIdError,
    InvalidClassroomError,
    NotFoundClassroomError,
    WrongFormatError,
)
from .models import Classroom


class Catalog:
    def __init__(self):
        self.rooms = {}

    def add(self, classroom: Classroom):
        if classroom.id in self.rooms:
            raise DuplicateIdError(classroom.id)
        self.rooms[classroom.id] = classroom

    def get(self, classroom_id: str):
        if classroom_id not in self.rooms:
            raise NotFoundClassroomError()
        return self.rooms[classroom_id]

    def remove(self, classroom_id: str):
        if classroom_id not in self.rooms:
            raise NotFoundClassroomError()
        del self.rooms[classroom_id]

    def find_by_category(self, category: str) -> list[Classroom]:
        filtered_rooms = []
        for room in self.rooms.values():
            if room.category == category:
                filtered_rooms.append(room)
        return filtered_rooms

    def find_by_name(self, query: str) -> list[Classroom]:
        query = query.casefold()
        filtered_rooms = []
        for room in self.rooms.values():
            if query in room.title.casefold():
                filtered_rooms.append(room)
        return filtered_rooms

    def __len__(self) -> int:
        return len(self.rooms)

    def __iter__(self):
        return iter(self.rooms.values())

    def __contains__(self, classroom_id) -> bool:
        return classroom_id in self.rooms

    def save(self, path: str) -> None:
        rooms = []
        for room in self:
            rooms.append(asdict(room))

        data = {
            "format_version": 1,
            "rooms": rooms,
        }

        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

    def load(self, path: str) -> None:
        try:
            with open(path, encoding="utf-8") as file:
                data = json.load(file)
        except (json.JSONDecodeError, UnicodeDecodeError) as error:
            raise CorruptedFileError() from error

        if not isinstance(data, dict):
            raise CorruptedFileError()

        version = data.get("format_version")
        if type(version) is not int:
            raise CorruptedFileError()
        if version != 1:
            raise WrongFormatError()

        rooms = data.get("rooms")
        if not isinstance(rooms, list):
            raise CorruptedFileError()

        temporary_catalog = Catalog()
        try:
            for room_data in rooms:
                room = Classroom(**room_data)
                temporary_catalog.add(room)
        except (TypeError, InvalidClassroomError, DuplicateIdError) as error:
            raise CorruptedFileError() from error

        self.rooms = temporary_catalog.rooms
