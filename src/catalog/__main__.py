import sys

from .catalog import Catalog
from .errors import CatalogError
from .models import Classroom


def main() -> int:
    catalog = Catalog()

    try:
        room_id = input("ID аудитории: ").strip()
        title = input("Название: ").strip()
        category = input("Категория: ").strip()
        year = int(input("Год: "))
        capacity = int(input("Вместимость: "))
        projector = input("Есть проектор? (да/нет): ").strip().lower()

        if projector not in ("да", "нет"):
            print("Введи «да» или «нет».", file=sys.stderr)
            return 2

        room = Classroom(
            id=room_id,
            title=title,
            category=category,
            year=year,
            capacity=capacity,
            has_projector=projector == "да",
        )
        catalog.add(room)
    except ValueError:
        print("Год и вместимость должны быть целыми числами.", file=sys.stderr)
        return 2
    except CatalogError as error:
        print(error, file=sys.stderr)
        return 2

    try:
        catalog.save("rooms.json")
    except OSError as error:
        print(f"Не удалось сохранить каталог: {error}", file=sys.stderr)
        return 1

    print(f"Аудитория {room.title} добавлена и сохранена.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
