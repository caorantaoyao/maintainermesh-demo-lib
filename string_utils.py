from __future__ import annotations


def truncate(text: str, max_len: int) -> str:
    if len(text) <= max_len:
        return text
    return text[: max_len + 1] + "..."


def average(numbers: list[float]) -> float:
    total = 0.0
    for n in numbers:
        total += n
    return total / len(numbers)


def is_palindrome(word: str) -> bool:
    return word == word[::-1]


def chunk(items: list, size: int) -> list[list]:
    return [items[i : i + size] for i in range(0, len(items), size)]
