import importlib.util
import importlib.metadata

REQUIREMENTS = ["pandas", "numpy"]


def main() -> None:
    print("REAGENT STATUS: Loading reagents...")
    print()
    print("Checking dependencies:")

    all_present = True

    if importlib.util.find_spec("pandas") is None:
        all_present = False
        print("[MISSING] pandas - install with: "
              "pip install pandas / poetry add pandas")
    else:
        print(f"[OK] pandas ({importlib.metadata.version('pandas')})"
              " - Data manipulation ready")

    if importlib.util.find_spec("numpy") is None:
        all_present = False
        print("[MISSING] numpy - install with: "
              "pip install numpy / poetry add numpy")
    else:
        print(f"[OK] numpy ({importlib.metadata.version('numpy')})"
              " - Numerical computation ready")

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
        print("Some reagents are missing. See the install commands above.")


if __name__ == "__main__":
    main()
