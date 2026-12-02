import sys

# from aocd.examples import Example
# from aocd.models import Puzzle

# data: str = sys.stdin.read().strip()


# data: str = Puzzle(2026, day=1).examples[0].input_data
# data: str = Puzzle(2026, 2).input_data.strip()


def part_one(data: str):

    # roygbv
    # {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

    to_num = {c: i for i, c in enumerate("roygbv")}

    # distance travelled is new letter position - old letter position mod 6
    #  result of 0 is a distance of 6

    length = 0
    prev = "r"  # starts on r

    for c in data[0:]:
        result = (to_num[c] - to_num[prev]) % 6
        if result > 0:
            length += result
        else:
            length += 6
        prev = c

    return length


def part_two(data: str):
    to_num = {c: i for i, c in enumerate("roygbv")}

    length = 0
    prev = "r"  # starts on r

    rank = {c: i for i, c in enumerate("rvbgyo")}
    sortedData = "".join(sorted(data, key=rank.__getitem__))

    for c in sortedData[0:]:
        result = (to_num[c] - to_num[prev]) % 6
        if result > 0:
            length += result
        else:
            length += 6
        prev = c

    return length


# print(part_one(data))
# print(part_two(data))
