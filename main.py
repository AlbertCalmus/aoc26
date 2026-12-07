import argparse
import importlib
import time
from pathlib import Path


def timed(label, func, *args):
    start = time.perf_counter()
    result = func(*args)
    print(f"{label}: {(time.perf_counter() - start) * 1000:.4f} ms")
    return result


def run_day(day: int):
    day_str = f"day{day:02d}"
    module_name = f"days.{day_str}"
    input_path = Path(__file__).parent / "inputs" / f"{day_str}.txt"

    try:
        module = importlib.import_module(module_name)
    except ImportError:
        print(
            f"❌ Could not import {module_name}. Make sure 'days/{day_str}.py' exists."
        )
        return

    if input_path.exists():
        data = input_path.read_text().strip()
    else:
        print(f"⚠️ Input file {input_path} not found.")
        data = ""

    parse1 = getattr(module, "parse", None)
    parse2 = getattr(module, "parse2", None)

    print()
    parsed = {1: timed("🔧 Parse", parse1, data) if parse1 else data}
    parsed[2] = timed("🔧 Parse2", parse2, data) if parse2 else parsed[1]

    for part in (1, 2):
        solve = getattr(module, f"part{part}", None)
        if solve is None:
            print(f"\nPart {part} not implemented.")
            continue

        print(f"\n⭐ Part {part}:")
        result = timed("Time", solve, parsed[part])
        print(f"Result: {result}")


def main():
    parser = argparse.ArgumentParser(description="Advent of Code 2026 Runner")
    parser.add_argument("day", type=int, help="Day number to run (e.g., 1)")
    run_day(parser.parse_args().day)


if __name__ == "__main__":
    main()
