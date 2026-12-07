import importlib
import sys
import os
import site


REAGENTS = {
    "pandas": "Data manipulation",
    "numpy": "Numerical computation",
}


def load_reagent(name: str) -> None:
    try:
        module = importlib.import_module(name)
    except ImportError:
        return None
    return (module.__version__)
    return getattr(module, "__version__", "unknown")


def main():
    print("REAGENT STATUS: Loading reagents...")
    print()
    print("Checking dependencies:")
    missing = []
    for name, purpose in REAGENTS.items():
        version = load_reagent(name)
        if version is None:
            print(f"[MISSING] {name} - {purpose} unavailable")
            missing.append(name)
        else:
            print(f"[OK] {name} ({version}) - {purpose} ready")
    print()
    print("pip vs Poetry:")
    print("requirements.txt declares what to install; pip resolves it at install time.")
    print("pyproject.toml declares the same constraints, and Poetry pins the resolved")
    print("versions in poetry.lock so every install is identical.")
    print()
    if missing:
        print(f"Missing reagents: {', '.join(missing)}")
        print("")
        print("pip: pip install -r ex0/requirements.txt")
        print("poetry: poetry install && poetry run python ex0/loading.py")
        print()
    else:
        print("All reagents present and acconted for.")


if __name__ == "__main__":
    print()
    main()
