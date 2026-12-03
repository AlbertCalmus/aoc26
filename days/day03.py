def parse(raw_data: str) -> tuple[list[tuple[int, int]], set[tuple[int, int]]]:
    lines = raw_data.splitlines()
    pts = [
        (x, y) for y, line in enumerate(lines) for x, c in enumerate(line) if c == "#"
    ]
    trees = set(pts)
    return pts, trees


def part1(data: tuple[list[tuple[int, int]], set[tuple[int, int]]]):
    pts, trees = data
    result = 0
    for i, (ax, ay) in enumerate(pts):
        for j in range(i + 1, len(pts)):
            (bx, by) = pts[j]
            if ay != by:
                break  # pts is y-sorted so all following b trees will have by != ay
            d = bx - ax
            result += ((ax, ay + d) in trees) and ((bx, by + d) in trees)
    return result


def part2(data: tuple[list[tuple[int, int]], set[tuple[int, int]]]):
    pts, trees = data
    result = 0
    for i, (ax, ay) in enumerate(pts):
        for j in range(i + 1, len(pts)):
            (bx, by) = pts[j]
            if by - ay > ax:
                break  # pts is y-sorted so all following b trees will have greater or equal by
            if ax >= bx:
                continue
            dx = bx - ax
            dy = by - ay
            result += ((bx - dy, by + dx) in trees) and ((ax - dy, ay + dx) in trees)
    return result
