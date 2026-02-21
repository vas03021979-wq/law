from law import greet


def test_greet_default() -> None:
    assert greet() == "Hello from law!"


def test_greet_custom_name() -> None:
    assert greet("Python") == "Hello from Python!"
