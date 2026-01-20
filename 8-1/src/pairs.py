import math
from .junction_box import JunctionBox

class Pair:
    def __init__(self, jb1: JunctionBox, jb2:JunctionBox):
        self.jb1: JunctionBox = jb1
        self.jb2: JunctionBox = jb2
        self.distance = math.sqrt( (self.jb2.x-self.jb1.x)**2 + (self.jb2.y-self.jb1.y)**2 + (self.jb2.z-self.jb1.z)**2 )

class Pairs:

    def __init__(self, pairs: list[Pair] | None = None):
        self.pairs = pairs if pairs is not None else []

    def __getitem__(self, key) -> 'list[Pair] | "Pairs"':
        if isinstance(key, slice):
            # return a NEW object with the sliced list
            return Pairs(self.pairs[key])
        else:
            # allow normal indexing
            return self.pairs[key]

    def __len__(self):
        return len(self.pairs)

    def create_pairs(self, junction_boxes: list[JunctionBox]) -> "Pairs":
        for i, item in enumerate(junction_boxes):
            for j in range(i+1, len(junction_boxes)):
                self.pairs.append(Pair(junction_boxes[i], junction_boxes[j]))
        return self

    def sort(self, reverse=False) -> "Pairs":
        self.pairs = sorted(self.pairs, key=lambda pair: pair.distance, reverse=reverse)
        return self
