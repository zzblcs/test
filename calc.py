"""Basic arithmetic helpers."""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("division by zero")
    return a / b


if __name__ == "__main__":
    print(add(1, 2))
    print(subtract(5, 3))
    print(multiply(4, 3))
    print(divide(10, 2))
