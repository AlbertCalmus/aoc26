from collections import defaultdict, deque


def bi_add(g: defaultdict, frm: int, to: int):
    g[frm].add(to)
    g[to].add(frm)


def parse(raw_data: str) -> defaultdict:
    lines = raw_data.splitlines()
    g = defaultdict(set)
    for l in lines:
        parts = l.replace("-", ",").split(",")
        frm = int(parts[0])
        for to in parts[1:]:
            bi_add(g, int(frm), int(to))
    return g


def bfs(g, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        n = q.popleft()
        for m in g[n]:
            if m not in dist:
                dist[m] = dist[n] + 1
                q.append(m)
    return dist


def part1(g: defaultdict):
    edge_size = int(len(g) ** 0.5)
    corners = [n for n in g if len(g[n]) == 2]
    d1 = bfs(g, corners[0])
    side = next(c for c in corners if d1[c] == edge_size - 1)
    d2 = bfs(g, side)
    return next(n for n in g if d1[n] == d2[n] == edge_size - 1)


def part2(g: defaultdict):
    l1, l2, l3 = ((47, 30), (29, 59), (56, 35))
    edge_size = int(len(g) ** 0.5)
    corners = [n for n in g if len(g[n]) == 2]
    corner_distances = {corner: bfs(g, corner) for corner in corners}
    for cA in corners:
        adjacent_corners = [
            c for c in corners if corner_distances[cA][c] == edge_size - 1
        ]
        for cB in adjacent_corners:
            cC = next(c for c in adjacent_corners if c != cB)
            x1 = (corner_distances[cA][1] + corner_distances[cB][1] - 40) / 2
            x2 = (corner_distances[cA][2] + corner_distances[cB][2] - 40) / 2
            x3 = (corner_distances[cA][3] + corner_distances[cB][3] - 40) / 2
            y1 = (corner_distances[cA][1] + corner_distances[cC][1] - 40) / 2
            y2 = (corner_distances[cA][2] + corner_distances[cC][2] - 40) / 2
            y3 = (corner_distances[cA][3] + corner_distances[cC][3] - 40) / 2
            dx, dy = l1[0] - x1, l1[1] - y1
            if (
                (x1 + dx, y1 + dy) == l1
                and (x2 + dx, y2 + dy) == l2
                and (x3 + dx, y3 + dy) == l3
            ):
                x2026 = (
                    corner_distances[cA][2026] + corner_distances[cB][2026] - 40
                ) / 2
                y2026 = (
                    corner_distances[cA][2026] + corner_distances[cC][2026] - 40
                ) / 2
                return f"{int(x2026 + dx)},{int(y2026 + dy)}"
