from dataclasses import dataclass, InitVar

InitVar
import re

type Body = list[str]
PLACE = "#"
SPACE = "."

@dataclass(slots=True)
class Face:
    body: InitVar[Body]
    surface: list
    depth: list
    width: int = 0

    def __post_init__(self, body: Body):
        self._set_face(body)
        self.width = len(body)

    def _set_face(self, body: Body):
        body_width = len(body[0])
        for slice in body:
            for start_gap, character in enumerate(slice):
                if character == PLACE:
                    self.surface.append(start_gap)
                    break
            for end_gap, character in enumerate(reversed(slice)):
                if character == PLACE:
                    start_gap = self.surface[-1]
                    self.depth.append(body_width - start_gap - end_gap)
                    break

@dataclass(slots=True)
class Body:
    body: list[str]  # elements = width

    def __len__(self) -> int:
        return len(self.body)

    def __iter__(self):
        return self.body

    @property
    def min_width(self) -> int:
        return min(len(width) for width in self.body)

    @property
    def max_width(self) -> int:
        return max(len(width) for width in self.body)

    @property
    def min_len(self) -> int:
        return self.rotate_90().min_width

    @property
    def max_len(self) -> int:
        return len(self.body)

    def rotate_90(self) -> "Shape":
        rotated_body = []
        for i in range(self.max_len):
            rotated_body.append("".join([w[i] for w in self.body]))
        return Shape(body=rotated_body)

    def flip_left_right(self) -> "Shape":
        flipped = [w[::-1] for w in self.body]
        return Shape(body=flipped)

    def flip_up_down(self) -> "Shape":
        return Shape(body=self.body[::-1])

    def get_face(self) -> Face:
        return Face(self.body)





@dataclass(slots=True)
class Shape:
    body: Body  # elements = width

    @property
    def faces(self) -> list[Face]:
        """Shape has maximum 8 faces = 4 directions * 2 (standard + mirrored) """
        return self.get_faces(self.body)

    def get_faces(self, body: Body) -> list[Face]:
        faces = []
        _body = body.copy()
        for _ in range(4):
            faces.append(_body.get_face())
            _body = _body.rotate_90()
        _body = _body.flip_left_right()
        for _ in range(4):
            self.faces.append(_body.get_face())
            _body = _body.rotate_90()

        # remove duplicates
        return list(set(faces))

    @property
    def min_width(self) -> int:
        return min(len(width) for width in self.body)

    @property
    def max_width(self) -> int:
        return max(len(width) for width in self.body)

    @property
    def min_len(self) -> int:
        return self.rotate_90().min_width

    @property
    def max_len(self) -> int:
        return len(self.body)

    def rotate_90(self) -> "Shape":
        rotated_body = []
        for i in range(self.max_len):
            rotated_body.append("".join([w[i] for w in self.body]))
        return Shape(body=rotated_body)

    def flip_left_right(self) -> "Shape":
        flipped = [w[::-1] for w in self.body]
        return Shape(body=flipped)

    def flip_up_down(self) -> "Shape":
        return Shape(body=self.body[::-1])


class Present:
    variants: list[Shape]

if __name__ == '__main__':

    body = Body([ "###",
                    "#..",
                    "###"])
    face = body.get_face()
    shape = Shape([ "###",
                    "#..",
                    "###"])
    a = shape.rotate_90()
    b = shape.flip_left_right()
    c = shape.flip_up_down()

    pass
