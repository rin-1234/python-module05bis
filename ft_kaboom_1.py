def main() -> None:
    print("=== Kaboom 1 ===")
    print("Access to alchemy/grimoire/dark_spellbook.py directly")
    print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION",
          flush=True)
    # メッセージを表示してから import する。ここで循環 import が爆発する。
    # (ファイル先頭以外の import は flake8 E402 になるので関数内に置く)
    from alchemy.grimoire.dark_spellbook import dark_spell_record

    print(dark_spell_record("Necromancy", "Bats and frogs"))


if __name__ == "__main__":
    main()
