# Ensure importing the CLI module is covered
def test_cli_import():
    import importlib
    importlib.import_module("app.calculator.cli")
