"""試薬の搬入: 宣言したライブラリがすべて読み込めるかを確認する。"""

import importlib
import importlib.metadata

# requirements.txt と pyproject.toml で宣言したライブラリと、その用途。
# ライブラリを増やすときはここに 1 行足すだけでよい。
REAGENTS: dict[str, str] = {
    "pandas": "Data manipulation",
    "numpy": "Numerical computation",
}


def get_installed_version(name: str) -> str | None:
    """ライブラリを import してバージョンを返す。無ければ None を返す。"""
    try:
        importlib.import_module(name)
    except ImportError:
        return None
    return importlib.metadata.version(name)


def check_reagents() -> list[str]:
    """各ライブラリの状態を表示し、見つからなかったものを返す。"""
    missing: list[str] = []
    print("Checking dependencies:")
    for name, ability in REAGENTS.items():
        version = get_installed_version(name)
        if version is None:
            print(f"[MISSING] {name} - {ability} unavailable")
            missing.append(name)
        else:
            print(f"[OK] {name} ({version}) - {ability} ready")
    return missing


def print_install_help(missing: list[str]) -> None:
    """足りないライブラリを pip と Poetry で入れる方法を表示する。"""
    names = " ".join(missing)
    print("To bring the missing reagents into the laboratory:")
    print("  with pip:")
    print("    pip install -r ex0/requirements.txt")
    print(f"    (or only the missing ones: pip install {names})")
    print("  with Poetry:")
    print("    cd ex0 && poetry install")
    print(f"    (or add them to pyproject.toml: poetry add {names})")


def print_pip_vs_poetry() -> None:
    """pip と Poetry の依存関係管理の違いを表示する。"""
    print("pip vs Poetry:")
    print("  requirements.txt declares what to install; "
          "pip resolves it at install time.")
    print("  pyproject.toml declares the same constraints, "
          "and Poetry pins the resolved")
    print("  versions in poetry.lock so every install is identical.")


def main() -> None:
    print("REAGENT STATUS: Loading reagents...")
    print()
    missing = check_reagents()
    print()
    print_pip_vs_poetry()
    print()
    if missing:
        print_install_help(missing)
        print()
        print(f"Missing reagents: {', '.join(missing)}.")
    else:
        print("All reagents present and accounted for.")


if __name__ == "__main__":
    main()
