import pytest
from app.calculation import CalculationFactory
from app.calculator import Calculator, process_line, USAGE

def test_factory_known_ops():
    calc = CalculationFactory.create("add", 2, 3)
    assert calc.result() == 5
    calc = CalculationFactory.create("mul", 2, 3, 4)
    assert calc.result() == 24

def test_factory_unknown_op():
    with pytest.raises(ValueError):
        CalculationFactory.create("pow", 2, 3)

def test_help_and_exit():
    c = Calculator()
    assert "Commands:" in c.process("help")
    assert c.process("exit") == "__EXIT__"

@pytest.mark.parametrize("line, expected", [
    ("add 2 3", "5"),
    ("+ 2 3", "5"),
    ("sub 10 4", "6"),
    ("- 10 4", "6"),
    ("mul 2 3 4", "24"),
    ("* 2 3 4", "24"),
    ("/ 8 2", "4"),
    ("div 8 2", "4"),
])
def test_process_ok(line, expected):
    c = Calculator()
    assert c.process(line) == expected

@pytest.mark.parametrize("line, err", [
    ("div 8 0", "Error: Division by zero"),
    ("add 2", "Error: add requires at least 2 numbers"),
    ("sub 1", "Error: sub requires exactly 2 numbers"),
    ("pow 2 3", "Error: Unknown operation"),
    ("add two 3", "Error: Invalid number"),
])
def test_process_errors(line, err):
    c = Calculator()
    out = c.process(line)
    assert err in out

def test_history_command():
    c = Calculator()
    c.process("add 2 3")
    c.process("mul 2 3 4")
    hist = c.process("history")
    assert "add 2.0, 3.0 = 5.0" in hist
    assert "mul 2.0, 3.0, 4.0 = 24.0" in hist

def test_convenience_function():
    assert USAGE in process_line("help")
