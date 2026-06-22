"""Dummy module for testing Gitar PR review on prod."""


def add(a, b):
    return a + b


def is_even(n):
    return n % 2 == 0


def main():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert is_even(4) is True
    assert is_even(7) is False
    assert add(0, 0) == 0
    print("all assertions passed")


if __name__ == "__main__":
    main()
