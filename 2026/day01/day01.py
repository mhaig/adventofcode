import math
import sys
from collections import Counter


def part1(count: Counter[int]) -> int:
    return math.prod(num for num, _ in count.most_common(3))


def part2(count: Counter[int]) -> int:
    return math.prod(num for num, _ in count.most_common()[-3:])


def parse(input_list: list[str]) -> Counter[int]:
    return Counter(int(an_id) for an_id in input_list if an_id.strip())


def main() -> None:
    id_counter = parse(sys.stdin.readlines())

    print(f"Day 1 Part 1 Solution: {part1(id_counter)}")

    print(f"Day 1 Part 2 Solution: {part2(id_counter)}")


def test_parse():
    assert parse([]) == Counter()
    assert parse(["\n"]) == Counter()
    assert parse(["1", "2", "3"]) == Counter({1: 1, 2: 1, 3: 1})
    assert parse(["1\n", "2\n", "3\n"]) == Counter({1: 1, 2: 1, 3: 1})
    assert parse(["1\n", "2\n", "3\n", "\n"]) == Counter({1: 1, 2: 1, 3: 1})
    assert parse(
        ["1", "3", "5", "7", "5", "5", "7", "0", "3", "3", "7", "5"]
    ) == Counter({0: 1, 1: 1, 3: 3, 5: 4, 7: 3})


def test_part1():
    assert part1(Counter({2: 2, 3: 3, 5: 5, 7: 7})) == 105
    assert part1(Counter({2: 7, 3: 5, 5: 3, 7: 2})) == 30


def test_part2():
    assert part2(Counter({2: 2, 3: 3, 5: 5, 7: 7})) == 30
    assert part2(Counter({2: 7, 3: 5, 5: 3, 7: 2})) == 105


if __name__ == "__main__":
    main()
