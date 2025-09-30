from app.calculator import Calculator

def test_div_requires_two_operands():
    c = Calculator()
    out = c.process("div 1")
    assert "Error: div requires exactly 2 operands" in out
