"""The README's examples stay runnable: valid Python, and every `tc.<method>` they call exists.

No network: the examples are compiled and their calls checked against the client class,
so a renamed method or a typo in the README fails the tests before a release.
"""

import ast
import re
from pathlib import Path

from tradingcalendars import TradingCalendars

README = Path(__file__).resolve().parents[1] / "README.md"
BLOCKS = re.findall(r"```python\n(.*?)```", README.read_text(encoding="utf-8"), flags=re.S)


def _called_methods(source: str) -> set[str]:
    names = set()
    for node in ast.walk(ast.parse(source)):
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "tc"
        ):
            names.add(node.func.attr)
    return names


def test_readme_has_python_examples():
    assert BLOCKS, "README.md has no ```python examples"


def test_readme_examples_compile():
    for block in BLOCKS:
        compile(block, "README.md", "exec")


def test_readme_methods_exist():
    called = set().union(*(_called_methods(block) for block in BLOCKS))
    assert called, "README examples call no tc.<method>"
    missing = sorted(name for name in called if not callable(getattr(TradingCalendars, name, None)))
    assert not missing, f"README calls methods the client lacks: {missing}"
