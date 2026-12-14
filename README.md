# python-library-template

A template repository for creating Python libraries installed directly from GitHub.

## Repo Setup (delete this section and above after initial library setup)

1. Rename the `my_library` directory and replace `my_library` throughout the repo with the new import name. In `tests/__init__.py`, keep the `as library` alias.
2. Replace `my-library` with the distribution name. If the GitHub repository name differs, update the installation URL below.
3. Update the description in `pyproject.toml` and this README. Review the Python version and license.
4. Run `make install` to create the virtual environment, install dependencies, and refresh `uv.lock`.
5. Write the functions and classes you want others to import from your library. Update `tests/test_library.py` and the usage example below to match, then run `make test` and `make lint`.
6. Check GitHub repository settings:
   - Confirm branch protection settings (see the [dev docs](https://mitlibraries.github.io/guides/basics/github.html)).
   - Enable secret scanning.
   - Confirm Renovate has access to the repository for dependency updates (see `renovate.json`).

# my-library

A Python library that returns a greeting.

## Installation

From the project that will use the library, install it directly from GitHub:

```shell
uv add git+https://github.com/MITLibraries/my-library.git
```

This library is not published to PyPI. To update the consuming project's locked Git commit:

```shell
uv sync --upgrade-package my-library
```

## Usage

```python
from my_library import hello_world

print(hello_world())  # Hello, World!
```

## Development

- To preview a list of available Makefile commands: `make help`
- To install with dev dependencies: `make install`
- To update dependencies: `make update`
- To run unit tests: `make test`
- To lint the repo: `make lint`
- To automatically fix linting issues: `make lint-fix`
- To check dependencies for known vulnerabilities: `make security`

Set the library version in `pyproject.toml`. The installed package exposes it as `my_library.__version__`.
