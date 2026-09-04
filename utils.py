"""Small helpers for strings and lists."""


def reverse_string(text: str) -> str:
    return text[::-1]


def count_words(text: str) -> int:
    return len(text.split())


def unique(items: list) -> list:
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def chunk(items: list, size: int) -> list:
    if size <= 0:
        raise ValueError("size must be positive")
    return [items[i:i + size] for i in range(0, len(items), size)]


if __name__ == "__main__":
    print(reverse_string("hello"))
    print(count_words("hello world from python"))
    print(unique([1, 2, 2, 3, 1]))
    print(chunk([1, 2, 3, 4, 5], 2))
