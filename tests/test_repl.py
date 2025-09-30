from app.calculator import repl

def test_repl_happy_path():
    # Fake stdin provider
    inputs = iter(["help", "add 2 3", "", "history", "exit"])
    outs = []
    repl(stdin=lambda: next(inputs), stdout=outs.append)
    # We should have printed a welcome, then outputs for help, 5, history, and Bye!
    assert any("Calculator CLI" in line for line in outs)
    assert any("Commands:" in line for line in outs)
    assert "5" in outs
    assert any("add 2.0, 3.0 = 5.0" in line for line in outs)
    assert any("Bye!" in line for line in outs)
