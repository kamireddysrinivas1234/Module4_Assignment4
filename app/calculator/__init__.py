from __future__ import annotations
from typing import Callable
from app.calculation import CalculationFactory, Calculation
from app.operation import add, sub, mul, div, parse_numbers_lbyl, parse_numbers_eafp

# Register operations
for key, fn in {
    "add": add, "+": add,
    "sub": sub, "-": sub,
    "mul": mul, "*": mul,
    "div": div, "/": div,
}.items():
    CalculationFactory.register(key, fn)

USAGE = """\
Commands:
  add|+ <n1> <n2> [n3 ...]    -> sum
  sub|- <a> <b>               -> a - b
  mul|* <n1> <n2> [n3 ...]    -> product
  div|/ <a> <b>               -> a / b

Meta:
  help         Show this help
  history      Show this session's calculations
  exit|quit    Leave the REPL
"""

class Calculator:
    def __init__(self) -> None:
        self._history: list[Calculation] = []

    @property
    def history(self) -> list[Calculation]:
        return list(self._history)

    def _validate_division_lbyl(self, operands: list[float]) -> None:
        if len(operands) != 2:
            raise ValueError("div requires exactly 2 operands")
        if operands[1] == 0:
            raise ZeroDivisionError("Division by zero")

    def process(self, line: str) -> str:
        parts = line.strip().split()
        if not parts:
            return ""

        cmd = parts[0].lower()
        args = parts[1:]

        # Meta
        if cmd in {"exit", "quit"}:
            return "__EXIT__"
        if cmd == "help":
            return USAGE
        if cmd == "history":
            if not self._history:
                return "(no history yet)"
            return "\n".join(
                f"{c.op_name} {', '.join(map(str, c.operands))} = {c.result()}"
                for c in self._history
            )

        try:
            if cmd in {"div", "/"}:
                nums = parse_numbers_lbyl(args)
                self._validate_division_lbyl(nums)
            else:
                nums = parse_numbers_eafp(args)

            if cmd in {"add", "+", "mul", "*"} and len(nums) < 2:
                raise ValueError(f"{cmd} requires at least 2 numbers")
            if cmd in {"sub", "-"} and len(nums) != 2:
                raise ValueError("sub requires exactly 2 numbers")

            calc = CalculationFactory.create(cmd, *nums)
            value = calc.result()

        except Exception as exc:
            return f"Error: {exc}"

        self._history.append(calc)
        out = int(value) if float(value).is_integer() else value
        return str(out)

def process_line(line: str, *, _calc: Calculator | None = None) -> str:
    calc = _calc or Calculator()
    return calc.process(line)

def repl(stdin: Callable[[], str] = input, stdout: Callable[[str], None] = print) -> None:
    stdout("Calculator CLI — type 'help' to see commands")
    calc = Calculator()
    while True:
        line = stdin().strip()
        if not line:
            continue
        out = calc.process(line)
        if out == "__EXIT__":
            stdout("Bye!")
            break
        stdout(out)
