"""Validate Python 3.8 syntax without importing Ansible or AWS modules."""
import ast
from pathlib import Path


def main():
    sources = sorted(
        path for directory in ("plugins", "tests/unit")
        for path in Path(directory).rglob("*.py")
    )
    if not sources:
        raise SystemExit("No Ansible plugin or unit test source files found")
    for path in sources:
        ast.parse(path.read_bytes(), filename=str(path), feature_version=(3, 8))
    print(f"Validated Python 3.8 syntax for {len(sources)} plugin and unit-test files")


if __name__ == "__main__":
    main()
