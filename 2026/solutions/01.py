import sys
from collections import Counter

from aocd.examples import Example
from aocd.models import Puzzle

data: str = sys.stdin.read().strip()


# data: str = Puzzle(2025, day=1).examples[0].input_data
# data: str = Puzzle(2026, 1).input_data


def part_one(data: str):
    lines = data.split("\n")
    c = Counter()
    for line in lines:
        c[line] += 1

    answer = 1
    for s in c.most_common(3):
        answer *= int(s[0])

    return answer


def part_two(data: str):
    lines = data.split("\n")
    c = Counter()
    for line in lines:
        c[line] += 1

    li = list(c.items())
    least = sorted(li, key=lambda t: t[1])[:3]

    answer = 1
    for s in least:
        answer *= int(s[0])

    return answer


print(part_one(data))
print(part_two(data))
