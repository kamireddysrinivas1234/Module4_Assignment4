from app.calculator import Calculator

def test_empty_line_returns_nothing():
    c = Calculator()
    assert c.process("   ") == ""

def test_history_when_empty():
    c = Calculator()
    assert c.process("history") == "(no history yet)"

def test_div_invalid_number_lbyl_path():
    c = Calculator()
    out = c.process("div x 2")
    assert "Error: Invalid number" in out

def test_history_property_is_copy():
    c = Calculator()
    h1 = c.history
    h1.append("mutate?")
    assert len(c.history) == 0
