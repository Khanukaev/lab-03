from .errors import DuplicateIdError, NotFoundClassroomError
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
