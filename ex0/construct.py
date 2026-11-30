import sys


def main():
    if sys.prefix != sys.base_prefix:
        #仮想環境が作成されている
        print("LABORATORY STATUS: The laboratory is sealed")

    else:
        #仮想環境が作成されていない
        print(
            "LABORATORY STATUS: The laboratory is sealed\n"
            f"Current Python: {sys.prefix}\n"
            "WARNING: You are in the global environment!\n"
            "Every reagent you install here leaks into the whole system.\n"
            "To seal the laboratory, run: \n"
            "python3 -m venv lab_env\n"
            "source lab_env/bin/activate # On Unix\n"
            "lab_env\\Scripts\\activate # On Windows"
        )



if __name__ == "__main__":
    main()