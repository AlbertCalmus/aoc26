"""
r   0 (6k)
o   1 (6k + 1)
y   2 (6k + 2)
g   3 (6k + 3)
b   4 (6k + 4)
v   5 (6k + 5)
"""

from functools import cache, cmp_to_key

positions = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
sorting_positions = positions | {"r": 6}


@cache
def a_to_b(a: str, b: str) -> int:
    p_a, p_b = positions[a], positions[b]
    if p_b > p_a:
        return p_b - p_a
    else:
        return 6 - (p_a - p_b)


def part1(data: str) -> int:
    wp = "r" + data
    result = 0
    for k in range(len(wp) - 1):
        result += a_to_b(wp[k], wp[k + 1])
    return result


def part2(data: str) -> int:
    data = "".join(
        sorted(
            data,
            key=cmp_to_key(lambda a, b: sorting_positions[b] - sorting_positions[a]),
        )
    )
    return part1(data)
