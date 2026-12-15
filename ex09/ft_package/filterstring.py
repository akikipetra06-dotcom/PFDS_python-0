import sys
from .ft_filter import ft_filter


def filterstring(text: str, nb: int) -> list:
    """Return words from text whose length is strictly greater than nb."""
    assert isinstance(text, str) and isinstance(nb, int), (
        "the arguments are bad"
    )
    assert not isinstance(nb, bool), "the arguments are bad"
    assert all(c.isalnum() or c == ' ' for c in text), (
        "the arguments are bad"
    )
    words = text.split(' ')
    return [word for word in ft_filter(lambda word: len(word) > nb, words)]


def main():
    """Validate CLI arguments and print words longer than the given length."""
    try:
        assert len(sys.argv) == 3, "the arguments are bad"
        try:
            nb = int(sys.argv[2])
        except ValueError:
            raise AssertionError("the arguments are bad")
        print(filterstring(sys.argv[1], nb))
    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
