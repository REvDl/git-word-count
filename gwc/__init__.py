from importlib.metadata import version, PackageNotFoundError

try:
    __version__ = version("git-word-count")
except PackageNotFoundError:
    __version__ = "0.0.0"
