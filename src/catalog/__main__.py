from .catalog import Catalog
from .models import Classroom

room = Classroom(
    id="iownf",
    title="B-221",
    category="lecture",
    year=1990,
    capacity=320,
    has_projector=True,
)

catalog = Catalog()
catalog.add(room)
print(len(catalog))
catalog.save("rooms.json")
restored = Catalog()
restored.load("rooms.json")
print(restored.get("iownf").title)