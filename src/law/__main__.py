"""CLI entrypoint for `python -m law`."""

from .core import greet


def main() -> None:
    """Run a tiny demo command."""
    print(greet())


if __name__ == "__main__":
    main()
