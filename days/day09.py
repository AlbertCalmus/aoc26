from collections import deque


def parse(raw_data: str) -> list[list[str]]:
    lines = raw_data.splitlines()
    w = len(lines[0]) + 2
    return [["#"] * w] + [["#", *l, "#"] for l in lines] + [["#"] * w]


def display(grid: list[list[str]]):
    print("\n")
    for line in grid:
        print(
            ""
            .join(line)
            .replace("F", "┌")
            .replace("7", "┐")
            .replace("L", "└")
            .replace("J", "┘")
            .replace("-", "─")
            .replace("|", "│")
            .replace(".", "X")
        )
    print("\n")


def ngbrs(grid, x, y):
    row = grid[y]
    return row[x - 1], grid[y - 1][x], row[x + 1], grid[y + 1][x]


SCORES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def score(grid):
    s = 0
    for y, line in enumerate(grid):
        for x, tile in enumerate(line):
            if tile in SCORES:
                s += SCORES[tile] * (1 + 1000 * (x - 1) + (y - 1))
    return s


WALL_UP = "#L-J"
WALL_DOWN = "#F-7"
WALL_RIGHT = "#L|F"
WALL_LEFT = "#J|7"

MUST_UP = "|7F"
MUST_DOWN = "|JL"
MUST_RIGHT = "-J7"
MUST_LEFT = "-FL"

LEFT = (-1, 0)
RIGHT = (1, 0)
DOWN = (0, 1)
UP = (0, -1)

LDIR = {
    ("L", 0, 1): (1, 0),
    ("L", -1, 0): (0, -1),
    ("F", -1, 0): (0, 1),
    ("F", 0, -1): (1, 0),
    ("J", 0, 1): (-1, 0),
    ("J", 1, 0): (0, -1),
    ("7", 1, 0): (0, 1),
    ("7", 0, -1): (-1, 0),
    ("-", -1, 0): (-1, 0),
    ("-", 1, 0): (1, 0),
    ("|", 0, -1): (0, -1),
    ("|", 0, 1): (0, 1),
}


def follow_path(
    grid: list[list[str]], x: int, y: int, left: str, up: str, right: str, down: str
) -> tuple[int, int]:
    if left in MUST_LEFT:
        dx, dy = LEFT
    elif right in MUST_RIGHT:
        dx, dy = RIGHT
    elif down in MUST_DOWN:
        dx, dy = DOWN
    elif up in MUST_UP:
        dx, dy = UP
    else:
        return None, None
    current_x, current_y = x + dx, y + dy
    while grid[current_y][current_x] != ".":
        tile = grid[current_y][current_x]
        dx, dy = LDIR[tile, dx, dy]
        current_x, current_y = current_x + dx, current_y + dy
    return (current_x, current_y)


def get_constraint(
    grid: list[list[str]],
    x: int,
    y: int,
    left: str,
    up: str,
    right: str,
    down: str,
    full: bool | None = False,
) -> str | None:
    if (left in WALL_LEFT and up in WALL_UP) or (
        down in MUST_DOWN and right in MUST_RIGHT
    ):
        return "F"
    if (right in WALL_RIGHT and up in WALL_UP) or (
        down in MUST_DOWN and left in MUST_LEFT
    ):
        return "7"
    if (left in WALL_LEFT and down in WALL_DOWN) or (
        up in MUST_UP and right in MUST_RIGHT
    ):
        return "L"
    if (right in WALL_RIGHT and down in WALL_DOWN) or (
        up in MUST_UP and left in MUST_LEFT
    ):
        return "J"
    if (up in WALL_UP and down in WALL_DOWN) or (
        left in MUST_LEFT and right in MUST_RIGHT
    ):
        return "-"
    if (left in WALL_LEFT and right in WALL_RIGHT) or (
        down in MUST_DOWN and up in MUST_UP
    ):
        return "|"
    if full:
        end = follow_path(grid, x, y, left, up, right, down)
        if end == (x - 1, y):
            left = "#"
        elif end == (x, y - 1):
            up = "#"
        elif end == (x + 1, y):
            right = "#"
        elif end == (x, y + 1):
            down = "#"
        else:
            return None
        return get_constraint(grid, x, y, left, up, right, down, full=False)
    return None


def update(grid: list[list[str]], x: int, y: int, full: bool | None = False) -> bool:
    if grid[y][x] != ".":
        return False
    left, up, right, down = ngbrs(grid, x, y)
    c = get_constraint(grid, x, y, left, up, right, down, full)
    if c:
        grid[y][x] = c
        return True
    return False


def part1(grid: list[list[str]]):
    stale = set()
    for y, line in enumerate(grid):
        for x, tile in enumerate(line):
            if tile == ".":
                stale.add((x, y))
    while stale:
        (x, y) = stale.pop()
        if update(grid, x, y, full=False):
            for n in ((x - 1, y), (x, y - 1), (x + 1, y), (x, y + 1)):
                if grid[n[1]][n[0]] == ".":
                    stale.add(n)
    return score(grid)


def part2(grid: list[list[str]]):
    remaining = {
        (x, y)
        for y, line in enumerate(grid)
        for x, tile in enumerate(line)
        if tile == "."
    }
    q = deque(remaining)
    while q:
        (x, y) = q.popleft()
        if (x, y) not in remaining:
            continue
        if update(grid, x, y, full=True):
            remaining.remove((x, y))
            for n in [(x - 1, y), (x, y - 1), (x + 1, y), (x, y + 1)]:
                if n in remaining:
                    q.appendleft(n)
        else:
            q.append((x, y))
    return score(grid)
