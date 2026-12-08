def parse(raw_data: str) -> tuple[str, int, int]:
    lines = raw_data.splitlines()
    seed = lines[0].split(" ")[-1]
    start = int(lines[1].split(" ")[-1])
    length = int(lines[2].split(" ")[-1])
    return seed, start, length


def part1(data: tuple[str, int, int]):
    seed, start, length = data
    pwd, step = seed, 1
    while len(pwd) < start + length:
        pwd += pwd[step - 1 : 2 * step - 1][::-1]
        step += 1
    return pwd[start - 1 : start - 1 + length]


def get(seed: str, k: int, l: int | None = None):
    if not l:
        l = len(seed)
    if k < l:
        return seed[k]

    c_n = int((-1 + (1 + 8 * (k - l)) ** (1 / 2)) / 2)
    t_n = int((c_n + 1) * (c_n + 2) / 2)
    return get(seed, c_n + (t_n + l - k - 1), l)


def part2(data: tuple[str, int, int]):
    seed, start, length = data
    start += 100000000000000
    return "".join([get(seed, k) for k in range(start - 1, start - 1 + length)])
