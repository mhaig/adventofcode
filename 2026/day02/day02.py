import sys
from collections import Counter

POSITIONS = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def calculate_distance(start: str, finish: str) -> int:
    distance = POSITIONS[finish] - POSITIONS[start]
    if distance <= 0:
        distance += 6

    return distance


def part1(program: str) -> int:
    robot_distance = 0
    robot_waypoint = "r"

    for c in program:
        robot_distance += calculate_distance(robot_waypoint, c)
        robot_waypoint = c

    return robot_distance


def part2(program: str) -> int:
    """Find the furthest the robot could move with the instructions.

    Re-arrange the "program" in a way that causes the robot to move the
    furthest and return the total distance moved."""
    robot_distance = 0
    robot_waypoint = "r"

    instructions = Counter(program)

    # The puzzle prompt indicates that taking the instruction that will cause
    # the robot to move the furthest is the trick to make the robot travel long
    # distances.
    while instructions:
        largest_instruction = max(
            instructions, key=lambda x: calculate_distance(robot_waypoint, x)
        )

        robot_distance += calculate_distance(robot_waypoint, largest_instruction)
        robot_waypoint = largest_instruction
        instructions[largest_instruction] -= 1
        if instructions[largest_instruction] == 0:
            del instructions[largest_instruction]

    return robot_distance


def main() -> None:
    program = sys.stdin.read().strip()

    print(f"Day 2 Part 1 Solution: {part1(program)}")
    print(f"Day 2 Part 2 Solution: {part2(program)}")


def test_calculate_distance():
    assert calculate_distance("r", "r") == 6
    assert calculate_distance("r", "o") == 1
    assert calculate_distance("o", "b") == 3
    assert calculate_distance("b", "b") == 6
    assert calculate_distance("b", "v") == 1
    assert calculate_distance("v", "b") == 5


def test_part1():
    # r -> o  1
    # o -> y  1
    # y -> g  1
    # g -> b  1
    # b -> g  5
    assert part1("oygbg") == 9


def test_part2():
    # r -> o moves to r -> b 4
    # o -> y moves to b -> g 5
    # y -> g moves to g -> g 6
    # g -> b moves to g -> y 5
    # b -> g moves to y -> o 5
    assert part2("oygbg") == 25


if __name__ == "__main__":
    main()
