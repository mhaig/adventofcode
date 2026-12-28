import subprocess
import sys
from pathlib import Path

import pytest

root_dir = Path(__file__).resolve().parent.parent
data_dir = root_dir / "data"


def find_cases() -> list[tuple[str, str, str]]:
    cases = []
    paths = sorted(data_dir.glob("????/day*/input???.txt"))
    for p in paths:
        cases.append(
            (
                p.parent.parent.name,
                p.parent.name.removeprefix("day"),
                p.stem.removeprefix("input"),
            )
        )

    return cases


@pytest.mark.parametrize("year, day, case", find_cases())
def test_solution(year, day, case):
    day_dir = data_dir / f"{year}/day{day}"
    result = subprocess.run(
        [sys.executable, root_dir / f"{year}/day{day}/day{day}.py"],
        input=(day_dir / f"input{case}.txt").read_text(),
        capture_output=True,
        text=True,
        timeout=10,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    output_file = day_dir / f"output{case}.txt"
    expected_lines = output_file.read_text().splitlines()
    actual_lines = result.stdout.splitlines()
    assert expected_lines, f"{output_file} empty"
    for line in expected_lines:
        assert line in actual_lines
