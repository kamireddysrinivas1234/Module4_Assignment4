from typing import Iterable

def _parse_numbers_lbyl(parts: Iterable[str]) -> list[float]:
    nums: list[float] = []
    for p in parts:
        stripped = p.replace(".", "", 1).removeprefix("-")
        if not stripped.isdigit():
            raise ValueError(f"Invalid number: {p!r}")
        nums.append(float(p))
    return nums

def _parse_numbers_eafp(parts: Iterable[str]) -> list[float]:
    nums: list[float] = []
    for p in parts:
        try:
            nums.append(float(p))
        except Exception as exc:
            raise ValueError(f"Invalid number: {p!r}") from exc
    return nums

def add(*args: float) -> float:
    return sum(args)

def sub(a: float, b: float) -> float:
    return a - b

def mul(*args: float) -> float:
    result = 1.0
    for n in args:
        result *= n
    return result

def div(a: float, b: float) -> float:
    try:
        return a / b
    except ZeroDivisionError as exc:  # pragma: no cover
        raise ZeroDivisionError("Division by zero") from exc

parse_numbers_lbyl = _parse_numbers_lbyl
parse_numbers_eafp = _parse_numbers_eafp
