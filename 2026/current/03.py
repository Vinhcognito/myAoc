import sys
from dataclasses import dataclass

from aocd.examples import Example
from aocd.models import Puzzle

# data: str = sys.stdin.read().strip()


# data: str = Puzzle(2025, day=1).examples[0].input_data
data: str = Puzzle(2026, 3).input_data
data = """
#####
#####
#####
#####
#####
"""


@dataclass(frozen=True)
class Point:
    r: int
    c: int


class Grid:
    def __init__(self, input: str):
        self.d: dict[Point, str] = {}
        lines = input.strip().split("\n")

        self.rows = len(lines)
        self.cols = len(lines[0])

        for row, line in enumerate(lines):
            for col, c in enumerate(line):
                self.d[Point(row, col)] = c

    def count_squares(self):

        for t in self.get_trees():
            # get trees in same row
            t_row = []
            for i in range(self.rows):
                if i == t.r:
                    continue
                if self.d[Point(t.r,i)] == "#":
                    t_row.append(Point(t.r,i))
            # get trees in same col
            t_col = []
            for i in range(self.cols):
                if i == t.c:
                    continue
                if self.d[Point(i,t.c)] == "#":
                    t_col.append(Point(i,t.c))
            if 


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


def part_one(data: str):
    grid = Grid(data)
    for t in grid.get_trees():
        print(t)


def part_two(data: str):
    pass


print(part_one(data))
print(part_two(data))
