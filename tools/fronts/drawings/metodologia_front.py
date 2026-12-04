"""Atlantic coastline for the Metodologia Jurídica course chart."""

import json
from pathlib import Path

LAND = Path(__file__).with_name("atlantic_land.json")


def draw_base(layout):
    """Set the coast in a wide Atlantic chart or an upright phone chart."""
    coast = json.loads(LAND.read_text(encoding="utf-8"))["d"]
    transform = {
        "desktop": "translate(26 8) scale(1.24 .77)",
        "phone": "translate(-3 16) scale(.42 .94)",
    }[layout]
    return f'<path class="scene-land" transform="{transform}" d="{coast}"/>'
