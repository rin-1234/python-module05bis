"""実験室の封印: 仮想環境の中で Python が動いているかを判定する。"""

import os
import site
import sys


def print_paths(title: str, paths: list[str]) -> None:
    """タイトルを表示し、続けてパスを 1 行ずつ表示する。"""
    print(title)
    for path in paths:
        print(path)


def print_open_laboratory() -> None:
    """グローバル環境で動いていることを警告し、venv の作り方を示す。"""
    print("LABORATORY STATUS: You are working in the open")
    print()
    print(f"Current Python: {sys.executable}")
    print("Virtual Environment: None detected")
    print()
    print("WARNING: You are in the global environment!")
    print("Every reagent you install here leaks into the whole system.")
    print()
    print_paths("Global reagent installation path:", site.getsitepackages())
    print()
    print("To seal the laboratory, run:")
    print("python3 -m venv lab_env")
    print("source lab_env/bin/activate  # On Unix")
    print("lab_env\\Scripts\\activate  # On Windows")
    print()
    print("Then run this program again.")


def print_sealed_laboratory() -> None:
    """いま隔離されている仮想環境の情報を表示する。"""
    print("LABORATORY STATUS: The laboratory is sealed")
    print()
    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
    print(f"Environment Path: {sys.prefix}")
    print()
    print("SUCCESS: You are working in an isolated environment!")
    print("Safe to install reagents without affecting")
    print("the global system.")
    print()
    # venv のインストール先と、グローバルのインストール先を並べて違いを見せる
    print_paths("Reagent installation path:", site.getsitepackages())
    print()
    print_paths(
        "Global installation path (left untouched):",
        site.getsitepackages([sys.base_prefix]),
    )


def main() -> None:
    if sys.prefix != sys.base_prefix:
        print_sealed_laboratory()
    else:
        print_open_laboratory()


if __name__ == "__main__":
    main()
