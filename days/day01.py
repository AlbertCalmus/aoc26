from collections import Counter


def parse(raw_data: str) -> Counter:
    return Counter(raw_data.split())


def max_pop(d: dict[str, int]) -> int:
    """
    Finds the key with the biggest value in a dict d and pops (max_k, max_v) out of d
    """
    max_key, max_v = None, 0
    for k, v in d.items():
        if v > max_v:
            max_key, max_v = k, v
    del d[max_key]
    return int(max_key)


def min_pop(d: dict[str, int]) -> int:
    """
    Finds the key with the lowest value in a dict d and pops (min_k, min_v) out of d
    """
    min_key, min_v = None, float("inf")
    for k, v in d.items():
        if v < min_v:
            min_key, min_v = k, v
    del d[min_key]
    return int(min_key)


def part1(data: Counter) -> int:
    result = 1
    for _ in range(3):
        result *= max_pop(data)

    return result


def part2(data: Counter) -> int:
    result = 1
    for _ in range(3):
        result *= min_pop(data)

    return result
