from .catalog import Catalog
from .models import Classroom

room = Classroom(
    id="iownf",
    title="B-221",
    category="lecture",
    year=1990,
    capacity=320,
    has_projector="true",
)

catalog = Catalog()
catalog.add(room)
print(catalog.len())
