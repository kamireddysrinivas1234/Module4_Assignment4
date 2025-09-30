from __future__ import annotations
from dataclasses import dataclass
from typing import Callable

@dataclass(frozen=True)
class Calculation:
    op_name: str
    operands: tuple[float, ...]
    operation: Callable[..., float]

    def result(self) -> float:
        return self.operation(*self.operands)

class CalculationFactory:
    _registry: dict[str, Callable[..., float]] = {}

    @classmethod
    def register(cls, name: str, func: Callable[..., float]) -> None:
        cls._registry[name] = func

    @classmethod
    def create(cls, op_name: str, *operands: float):
        name = op_name.lower()
        if name not in cls._registry:
            raise ValueError(f"Unknown operation: {op_name!r}")
        return Calculation(op_name=name, operands=tuple(operands), operation=cls._registry[name])
