import sys
from dataclasses import dataclass

from aocd.examples import Example
from aocd.models import Puzzle

# data: str = sys.stdin.read().strip()


# data: str = Puzzle(2025, day=1).examples[0].input_data
data: str = Puzzle(2026, 3).input_data
data = """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""


@dataclass(frozen=True)
class Point:
    r: int
    c: int

    def get_square_points(self, length: int):
        li = [
            Point(self.r + length, self.c),
            Point(self.r, self.c + length),
            Point(self.r + length, self.c + length),
        ]
        yield from li

    def get_all_squares(self, size: int):
        """
        for a grid of size n:
        returns a list of tuple[point] of all squares and rotated squares with points at the edge of the grid
        starts with the points at the corners of the grid
            then each point walks one step clockwise

        min size = 2, returns the 4 points in a 2x2
        size 3, returns 2 squares

        """
        li = []
        for i in range(size - 2):
            p1 = Point(0, 0 + i)
            p4 = Point(size - 1, size - 1 - i)
            p2 = Point(p1.r + i, p4.c)
            p3 = Point(p4.r - i, p1.c)

            li.append((p1, p2, p3, p4))
        return li

    def __add__(self, other: Point):
        return Point(self.r + other.r, self.c + other.c)


class Grid:
    def __init__(self, input: str):
        self.d: dict[Point, str] = {}
        lines = input.strip().split("\n")

        self.rows = len(lines)
        self.cols = len(lines[0])
        self.s = set()

        for row, line in enumerate(lines):
            for col, c in enumerate(line):
                self.d[Point(row, col)] = c

    def count_squares(self):
        # check for each possible square for each tree
        for t in self.get_trees():
            self.check_squares(t)

        return len(self.s)

    def check_squares(self, t: Point):
        # check for all squares possible in this grid at this treepoint
        for i in range(1, self.rows):
            count = 0
            for p in t.get_square_points(i):
                if self.d.get(p, False) == "#":
                    count += 1
            if count == 3:
                self.s.add((t, i))

    def get_points(self):  # just locations
        yield from self.d

    def get_cells(self):  # (point, char) pairs
        yield from self.d.items()

    def get_trees(self):
        for p, ch in self.d.items():
            if ch == "#":
                yield p

    def __repr__(self):
        return "\n".join(
            "".join(self.d[Point(r, c)] for c in range(self.cols))
            for r in range(self.rows)
        )

    def count_squares_p2(self):
        # for each tree, check all possible squares
        pass


def part_one(data: str):
    grid = Grid(data)
    return grid.count_squares()


def part_two(data: str):
    grid = Grid(data)


# print(part_one(data))
print(part_two(data))
