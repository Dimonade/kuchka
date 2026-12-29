default:
    just --list

browser := env("BROWSER", "firefox")

alias fa := format-all
# Format all relevant files.
format-all:
    uv run ruff format
    taplo fmt
    prettier --write '**/*.md'

alias bn := bench
# Print the benchmark tables, to paste into benchmarks/README.md, against the release before this one.
bench previous:
    uv run python benchmarks/construction.py
    uv run python benchmarks/arrays.py --write
    uv run python benchmarks/matrix.py 3.11 3.12 3.13 3.14 3.15
    uv run python benchmarks/matrix.py 3.11 --against {{previous}}
    uv run python benchmarks/matrix.py 3.15 --against {{previous}}

alias ck := check
# Check the repository against the current code standards.
check:
    uv run python tools/generate_api.py --check
    uv run python tools/generate_overloads.py --check
    uv run python tools/generate_toc.py --check
    uv run ruff check
    uv run ruff format --check
    uv run mypy --strict --python-version 3.11 src/kuchka
    uv run ty check src/kuchka
    uv run pyrefly check

alias ts := test
# Run the doctests and the test suite.
test:
    uv run pytest -q --doctest-modules src/kuchka
    uv run pytest -q

alias tx := tox
# Run the doctests, the test suite, and the checks on every supported Python version.
tox:
    uv run tox

alias wt := watch-tools
# Run the checks on the newest tool versions the dependency floors allow, as a scheduled job would.
# `uv run` uses `uv.lock` while tox resolves fresh, so a failure here with `just check` green means a tool moved.
watch-tools:
    uv run tox -e lint,ty,pyright,pyrefly,3.15

alias pf := preflight
# Run the machine part of the release checklist (tox covers `watch-tools`), then check the version, the lock and the changelog.
preflight: check test tox
    uv run python .ci/check_release.py --final

alias ga := generate-api
# Regenerate `src/kuchka/_api.py`, the names promoted to the top level, after changing a leaf `__all__`.
generate-api:
    uv run python tools/generate_api.py
    uv run ruff format src/kuchka/_api.py

alias go := generate-overloads
# Regenerate the `*` and `/` overloads of the linear quantity types and of the generic containers, after adding or changing a type.
generate-overloads:
    uv run python tools/generate_overloads.py

alias gt := generate-toc
# Regenerate the table of contents of `README.md`, after adding or renaming a heading.
generate-toc:
    uv run python tools/generate_toc.py
    prettier --write README.md

alias dfp := develop-fetch-pull
# Switch to develop, fetch, and pull changes.
develop-fetch-pull:
    git switch develop
    git fetch -p
    git pull -r

alias ct := covtest
# Run coverage on tests and present results.
covtest: check
    if [ -z "${CI:-}" ]; then clear; fi
    uv run coverage erase
    uv run coverage run --branch -m pytest --doctest-modules src/kuchka
    uv run coverage run --branch --append -m pytest -s
    uv run coverage report --show-missing
    uv run coverage html
    if [ -z "${CI:-}" ]; then {{ browser }} htmlcov/ & fi
