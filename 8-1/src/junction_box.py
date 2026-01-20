from pathlib import Path

Coordinates = tuple[int, int, int]

class JunctionBox:
    id: int
    x: int
    y: int
    z: int

    def __init__(self, id: int, coordinates: Coordinates):
        self.id = id
        (self.x, self.y, self.z) = coordinates

def load_junction_boxes(path: Path) -> list[JunctionBox]:
    with open(path, "r") as file:
        data = list(file)

    junction_boxes = []
    for id, item in enumerate(data):
        tokens = item.split(",")
        coordinates = Coordinates(int(t.strip()) for t in tokens)  # ignore extra tokens
        if len(coordinates) != 3:
            raise ValueError("Each line must contain exactly three coordinates.")
        junction_boxes.append(JunctionBox(id, coordinates))

    return junction_boxes