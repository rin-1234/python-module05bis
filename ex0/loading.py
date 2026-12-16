import importlib

REAGENTS = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
}


def load_reagent(name: str) -> str | None:
    try:
        module = importlib.import_module(name)
    except ModuleNotFoundError as e:
        if e.name == name:
            print(f"[MISSING] {name} - install with: "
                  f"pip install {name} / poetry add {name}")
        else:
            print(f"[BROKEN] {name} - its dependency '{e.name}' is missing")
        return None
    except ImportError as e:
        print(f"[BROKEN] {name} - installed but cannot be imported: {e}")
        return None
    return str(getattr(module, "__version__", "unknown"))


def main() -> None:
    print("REAGENT STATUS: Loading reagents...")
    print()
    print("Checking dependencies:")

    all_present = True
    for name, message in REAGENTS.items():
        version = load_reagent(name)
        if version is None:
            all_present = False
        else:
            print(f"[OK] {name} ({version}) - {message}")

    print()
    print("pip vs Poetry:")
    print("  requirements.txt declares what to install; "
          "pip resolves it at install time.")
    print("  pyproject.toml declares the same constraints, "
          "and Poetry pins the resolved")
    print("  versions in poetry.lock so every install is identical.")
    print()

    if all_present:
        print("All reagents present and accounted for.")
    else:
        print("Some reagents are missing or broken.")
        print("Install them all with: pip install -r ex0/requirements.txt")
        print("or: poetry install")


if __name__ == "__main__":
    main()
