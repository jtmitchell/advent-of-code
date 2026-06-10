# LLM Instructions for This Project

## Overview

This is a set of Python scripts for the yearly [Advent of Code challenges](https://adventofcode.com/).

The Python environment is managed by [uv](https://docs.astral.sh/uv/).
Refer to the file `.python-version` for the Python version.


Code quality is enforced using [Ruff](https://docs.astral.sh/ruff/) for linting and formatting and [Basedpyright](https://github.com/detachhead/basedpyright) for type checking.

Task automation is handled by [just](https://github.com/casey/just).

## General Tone

- If I tell you that you are wrong, think about whether or not you think that's true and respond with facts.
- Avoid apologizing or making conciliatory statements.
- It is not necessary to agree with the user with statements such as "You're right" or "Yes".
- Avoid hyperbole and excitement, stick to the task at hand and complete it pragmatically.
- Avoid words like seamless, captivating

## Project Structure

- The toplevel `puzzles.py` file is a wrapper that loads and runs the puzzle for a day and puzzle part, based on teh command line input.
- Each puzzle is in its own directory under `advent_of_code/`
  - For each puzzle there is a `README.md` that defines the puzzle and its parts
  - Each puzzle has two parts, with part two unlocked once part one is successfully completed. The tests are in `test_puzzle.py`
  - Each part of the puzzle has a test case
    - sample data is read from `sample.txt`
    - the expected solution is asserted
  - The code to solve each part of the puzzle is in `puzzle.py`
- The justfile has tasks to
  - create a new day puzzle using cookiecutter templates
  - run the tests for a day puzzle with the sample data
  - solve the puzzle with the real data


## Workflow Rules

- **ALWAYS run `uv run ruff check` before telling me that work is finished**
  - This is mandatory for every feature, bugfix, or code change
  - Fix all linting errors or the CI/CD will fail

- Run `uv run pytest` to verify all tests pass after code changes
- Update documentation when adding new features or changing behavior

## Best Practices

### Code Style & Linting

- Follow [PEP8](https://peps.python.org/pep-0008/) style guidelines.
- Use double quotes for strings
- Keep imports organized and sorted (stdlib, third-party, local) unused imports are removed (Ruff will check this).
- Prefer f-strings for string formatting.
- `open()` should be replaced by pathlib `Path.open()`
- use dotenv for environment variables in a .env file
- First line of docstring must be in imperative mood
- Avoid having more than 5 params to functions, use a dataclass or pydantic model if it makes sense
- If in need of a http client prefer httpx over requests
- Always ask first before adding 3rd party libraries and provide choices if there are multiple candidates
- Prefer small, composable functions over large monolithic scripts. But do not create too many functions
- If you need to run a python file use `uv run myfile.py` this will ensure that it is using the correct virtualenv

#### Type Hinting

All Python code uses type hints with the following rules:

- All function and method signatures must have type hints for arguments and return values.
- Use `TYPE_CHECKING` blocks for imports that are only needed for type hints, to avoid
  circular imports and runtime overhead.
- Forward references in annotations should use strings: `"Company | None"` when the
  type is only available under `TYPE_CHECKING`.
- Use `from __future__ import annotations` only when needed for forward references in
  older patterns - prefer explicit string annotations instead.
- pytest fixture arguments do not need type hints; type hint local variables where the
  type is not obvious from the assignment.
- Avoid `Any` except where required by Django interfaces or third-party libraries.
  When used, prefer to contain it at the boundary (e.g. factory fixtures typed as `Any`
  because factory-boy does not expose precise types).
- Use `X | Y` union syntax rather than `Optional[X]` or `Union[X, Y]`.


### Testing

- Use [pytest](https://docs.pytest.org/) with [pytest-django](https://pytest-django.readthedocs.io/)
- Place end-to-end tests in `tests/` directory
- Place app-specific tests in each app's `tests/` directory
- Put global fixtures into `tests/fixtures.py`. These will be loaded by the root `conftest.py`
- Test views, models, forms, and management commands
- Use factory-boy for creating test data
- Run tests with: `uv run pytest`

- Type hinting
  Tests do not need to type hint fixture arguments. Do type hint local variables where
  the type is not obvious from the assignment:

  ```python
  company: Company = company_factory()
  user: User = user_factory(contact=contact)
  ```

- Fixtures
  Use fixtures in preference to helper functions. Factory fixtures (fixtures that return
  a callable) follow the pattern:

  ```python
  @pytest.fixture
  def make_something():
      def _make(arg, optional=None):
          ...
      return _make
  ```

  Remove any fixture from a test signature that is not used in that test. Prefer the
  pytest-django built-in `rf` over a local `factory: RequestFactory` fixture.

- App fixtures and the top-level conftest
  Each Django app exposes its fixtures in `<app>/tests/fixtures.py`. These are
  registered globally in the root `conftest.py` via `pytest_plugins`:

  ```python
  pytest_plugins = [
      "users.tests.fixtures",
      "permissions.tests.fixtures",
      ...
  ]
  ```

  This makes every app's fixtures available to all tests without explicit imports.
  When adding a new app, register its `fixtures.py` here.

  Each `fixtures.py` exposes factory-boy classes as pytest fixtures following this pattern:

  ```python
  @pytest.fixture
  def company_factory(db: Any) -> Any:
      """Provide the CompanyFactory for creating Company model instances."""
      return factories.CompanyFactory
  ```

  The fixture returns the factory *class* (not an instance), so tests call it like a
  function: `company_factory()`. The `db` dependency ensures the database is available.
  Customisation is done via factory-boy kwargs: `company_factory(name="Acme")`.

  Shared higher-level fixtures that compose multiple factories (e.g.
  `holding_with_two_subsidiaries`) also live in `fixtures.py`. App-local fixtures that
  are only relevant to that app's own tests go in the app's `conftest.py` instead.


### Dependency Management

- **Package Manager**: Use UV exclusively (pip is blocked)
  - Add packages: `uv add package-name`
  - Add dev packages: `uv add --dev package-name`
  - Sync dependencies: `task setup` or `uv sync --dev`
- Dependencies are defined in `pyproject.toml`
- Never use `pip install` directly




### Documentation

- Document all public functions and classes with docstrings. Keep them short and to the point
- Write comments as full sentences ending with a period.
- Only add comments when it adds value for understanding
- Maintain a `README.md` with setup and usage instructions.


## Linting Commands

Pre-commit checks run before each commit. They are configured in `.pre-commit-config.yaml`.
- `pre-commit` - Run all the checks manually

Run linting with Just:
- `just lint` - Run all linting tools (Ruff)
- Or individually:
  - `uv run ruff check --fix .` - Fix linting issues
  - `uv run ruff format .` - Format code

Other useful commands:
- `just test` - Run all tests
