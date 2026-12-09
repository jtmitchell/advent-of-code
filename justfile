set dotenv-load := true

# This list of available targets
default:
    @just --list

# Install python DEV dependancies
install:
    uv sync
    uv run pre-commit install --hook-type pre-commit

# Create a new year
new_year:
    git tag $(uv version --short)
    uv version $(date +'%Y')
    git add . && git commit -m "Start new year $(date +'%Y')" && git push && git push origin tag $(uv version --short)

# Create a new day
new_day:
    uv run cookiecutter templates/ --output-dir advent_of_code/

# Run pytest
test day="":
    uv run pytest utils/ advent_of_code/{{day}}

# Solve a puzzle. Specify the day (and optional part). Use --help for options
solve +options="":
    uv run ./puzzles.py {{options}}
