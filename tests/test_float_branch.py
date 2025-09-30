from app.calculator import Calculator

def test_non_integer_output_branch():
    c = Calculator()
    # 5 / 2 -> 2.5 forces the 'else' branch of normalization (float stays float)
    assert c.process("div 5 2") == "2.5"
