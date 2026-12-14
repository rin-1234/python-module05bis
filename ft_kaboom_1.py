def main() -> None:
    print("=== Kaboom 1 ===")
    print("Access to alchemy/grimoire/dark_spellbook.py directly")
    print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")
    # 実行時に import する（先頭に置くと、上の print より先に爆発するため）
    from alchemy.grimoire.dark_spellbook import dark_spell_record

    result = dark_spell_record("Curse", "bats and frogs")
    print(f"Testing record dark spell: {result}")


if __name__ == "__main__":
    main()
