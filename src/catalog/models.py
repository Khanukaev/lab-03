from dataclasses import dataclass

from .errors import InvalidClassroomError


@dataclass
class Classroom:
    id: str
    title: str
    category: str
    year: int
    capacity: int
    has_projector: bool

    def __post_init__(self) -> None:
        for value in (self.id, self.title, self.category):
            if not isinstance(value, str) or not value.strip():
                raise InvalidClassroomError()

        if type(self.year) is not int or self.year <= 0:
            raise InvalidClassroomError()

        if type(self.capacity) is not int or self.capacity <= 0:
            raise InvalidClassroomError()

        if type(self.has_projector) is not bool:
            raise InvalidClassroomError()
