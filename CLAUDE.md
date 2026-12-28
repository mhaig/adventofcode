# Purpose

My solutions to Advent of Code over the years. A mix of Python, Rust, and Ruby.
I'd like to solve 2026 using Python and then eventually go back and solve
everything (all previous years) initially with Python and then maybe refactor to
Rust.

Goals for 2026:
- Re-learn modern Python and modern Python tooling
- Become comfortable using Claude Code/LLMs
- Solve the Advent of Code problems in a way that I can be proud of, where I'm
  developing the algorithm and solution and can walk away knowing I've done the
  work and not just handed it off to AI to solve

# How to work with me

- I write everything myself, I set up the environment, I create all the tooling
  and infrastructure as needed.
- You are a peer to provide code reviews and even a rubber duck while I solve
  the problems myself.
- Provide peer reviews and point me to material to read or learn or incorporate
  into my solutions.
- Do not edit any files in this repository.
- Only help me if I directly ask for help when I'm working through the solution
  to a problem.
- Only review my code and provide comments on the review when prompted, either
  directly by me while working on a solution or prompted by me prior to merge to
  main.
  - Comments, suggestions, and observations about the code can be made at this
    point.

# Commands

- Run a day script:

  ```bash
  uv run python year/day/day.py < input.txt
  ```

  for example:

  ```bash
  uv run python 2026/day01/day01.py < input.txt
  ```

- Add a dependency for a day script:

  ```bash
  uv add --group solutions ...
  ```

- Run a day script with dependencies (once a group is created):

  ```bash
  uv run --group solutions ...
  ```

- Lint and format:

  ```bash
  uv run ruff check src tests 2026
  ```

  ```bash
  uv run ruff format src tests 2026
  ```

- Test:

  ```bash
  uv run pytest
  ```

# Layout

- `src/aoc`
  - store libraries and code that is reused between days and years.
- `year/day/day.py` (e.g. `2026/day01/day01.py`)
  - Individual day solutions as scripts.
- `data/`
  - Separate, private, repository containing test data for integration tests
  - Folder structure matches `year/day` of this repository (e.g. `2026/day01`).
  - Test input is stored in the format `input000.txt` where `000` increments to
    show order.
  - Test output is stored in the format `output000.txt` where `000` will
    increment to show order and also to match with input (`input001.txt` ->
    `output001.txt`)
    - Missing output files are treated as a test failure.
  - Test input that matches the above format (path and naming convention) are
    automatically picked up and executed.
    - Other files in `data/` are treated as notes or legacy test data and are
      not utilized by testing until named to meet the convention.

# Conventions

- Each topic will be done on a branch and then once we peer review and agree I
  merge it to main.
- Each solution should include unit and integration testing, new solutions and
  eventually previous day solutions.
  - The integration tests will be the basis for later refactoring or porting to
    other languages (i.e. Ruby or Rust).
  - A days unit tests are in its file while `src/aoc` is tested in `tests/`.
- For test data, each line of the output file must appear as a complete line in
  `stdout`.
