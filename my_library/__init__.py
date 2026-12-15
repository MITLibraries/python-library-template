"""The my_library package."""

from importlib.metadata import version

from my_library.greeting import hello_world

__version__ = version("my-library")
__all__ = ["hello_world"]
