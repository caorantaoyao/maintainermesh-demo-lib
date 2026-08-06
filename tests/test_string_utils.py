import pytest

from string_utils import average, chunk, is_palindrome, truncate


def test_truncate_long_text():
    result = truncate("hello world", 5)
    assert result == "hello..."
    assert len(result.replace("...", "")) == 5


def test_truncate_short_text():
    assert truncate("hi", 10) == "hi"


def test_average_empty_returns_zero():
    assert average([]) == 0.0


def test_average_values():
    assert average([2.0, 4.0, 6.0]) == 4.0


def test_is_palindrome_case_insensitive():
    assert is_palindrome("Racecar") is True


def test_is_palindrome_non_palindrome():
    assert is_palindrome("hello") is False


def test_chunk_splits_list():
    assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
