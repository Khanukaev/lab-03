from dataclasses import dataclass


@dataclass
class Classroom:
    id: str
    title: str
    category: str
    year: int
    capacity: int
    has_projector: bool