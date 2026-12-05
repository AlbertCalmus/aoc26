from collections.abc import Callable
from functools import partial
from itertools import compress


def psh(n: int, p: int, cv: int):
    return cv * p + n if cv else n


def rep(a: int, b: int, cv: int):
    return int(str(cv).replace(str(a), str(b)))


def div(n: int, cv: int):
    return cv // n


def mul(n: int, cv: int):
    return cv * n


def rem(cv: int):
    return cv // 10


def _oct(cv: int):
    return int(oct(cv)[2:])


def parse(raw_data: str) -> list[Callable]:
    funcs = []
    btns = raw_data.split(" ")
    for btn in btns:
        if btn == "[oct]":
            funcs.append(_oct)
        elif btn == "[bksp]":
            funcs.append(rem)
        elif btn.startswith("[*"):
            funcs.append(partial(mul, int(btn[2:-1])))
        elif btn.startswith("[/"):
            funcs.append(partial(div, int(btn[2:-1])))
        elif "->" in btn:
            args = [int(arg) for arg in btn[1:-1].split("->")]
            funcs.append(partial(rep, args[0], args[1]))
        else:
            n = int(btn[1:-1])
            funcs.append(partial(psh, n, 10 ** len(str(n))))
    return funcs


def part1(funcs: list[Callable]):
    max_s = 3
    q, v = {(0, 1)}, {0}
    while q:
        n, s = q.pop()
        for func in funcs:
            r = func(n)
            v.add(r)
            if s < max_s:
                q.add((r, s + 1))
    return sum(v)


def part2(funcs: list[Callable]):
    max_r = 10_000
    v = bytearray(max_r)
    v[0] = 1
    q = [0]
    while q:
        n = q.pop()
        for func in funcs:
            r = func(n)
            if r < max_r and not v[r]:
                v[r] = 1
                q.append(r)
    return sum(compress(range(max_r), v))
