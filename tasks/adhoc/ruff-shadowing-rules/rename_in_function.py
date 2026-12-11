"""Rename one name inside the innermost function that contains a given line.

Usage: ``python3 rename_in_function.py FILE LINE OLD NEW``. Every ``ast.Name`` and
``ast.arg`` spelled OLD inside that function (its parameters, body, nested
comprehensions and lambdas) becomes NEW; attributes (``self.dir``) and keyword argument
names in calls (``f(dir=...)``) are left alone. It refuses when NEW is already used in
the function or the function calls the builtin OLD, and prints each line it changed. A
second run changes nothing, since OLD is gone.
"""

import ast
import pathlib
import sys


def main() -> None:
    """Rename the name in the function around the given line."""
    path: pathlib.Path = pathlib.Path(sys.argv[1])
    line: int = int(sys.argv[2])
    old: str = sys.argv[3]
    new: str = sys.argv[4]
    source: str = path.read_text()
    tree: ast.Module = ast.parse(source)
    functions: list[ast.FunctionDef | ast.AsyncFunctionDef] = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
        and node.lineno <= line <= (node.end_lineno or node.lineno)
    ]
    if not functions:
        raise SystemExit(f"{path}:{line}: no function contains this line")
    function: ast.FunctionDef | ast.AsyncFunctionDef = max(
        functions,
        key=lambda node: node.lineno,
    )
    spots: list[tuple[int, int]] = []
    node: ast.AST
    for node in ast.walk(function):
        match node:
            case ast.Name(id=name) if name == new:
                raise SystemExit(
                    f"{path}: {new} is already used in {function.name}"
                )
            case ast.arg(arg=name) if name == new:
                raise SystemExit(f"{path}: {new} is already a parameter")
            case ast.Call(func=ast.Name(id=name)) if name == old:
                raise SystemExit(
                    f"{path}:{node.lineno}: {old}(...) calls the builtin"
                )
            case ast.Name(id=name) if name == old:
                spots.append((node.lineno, node.col_offset))
            case ast.arg(arg=name) if name == old:
                spots.append((node.lineno, node.col_offset))
            case _:
                pass
    lines: list[str] = source.splitlines(keepends=True)
    row: int
    column: int
    for row, column in sorted(spots, reverse=True):
        text: str = lines[row - 1]
        start: int = len(text.encode()[:column].decode())
        if text[start : start + len(old)] != old:
            raise SystemExit(f"{path}:{row}: expected {old} at column {column}")
        lines[row - 1] = text[:start] + new + text[start + len(old) :]
        print(f"{path}:{row}: {lines[row - 1].rstrip()}")
    path.write_text("".join(lines))


if __name__ == "__main__":
    main()
