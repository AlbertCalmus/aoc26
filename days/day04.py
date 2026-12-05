def parse(raw_data: str) -> list[str]:
    return raw_data.splitlines()


def part1(data: list[str]):
    total = 0
    for barcode in data:
        known = [(i, c) for i, c in enumerate(barcode) if c != "?"]
        mod = max(1, len({c for _, c in known}))
        while True:
            seen = [None] * mod
            for i, c in known:
                s = seen[i % mod]
                if s is None:
                    seen[i % mod] = c
                elif s != c:
                    break
            else:
                break
            mod += 1
        total += mod
    return total


def part2(data: list[str]):
    return part1(["".join(data)])
