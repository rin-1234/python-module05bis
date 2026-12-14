from alchemy.grimoire.light_spellbook import light_spell_record


def main() -> None:
    print("=== Kaboom 0 ===")
    print("Using grimoire module directly")
    result = light_spell_record("Fantasy", "Earth, wind and fire")
    print(f"Testing record light spell: {result}")
    result = light_spell_record("Nothing", "stone, dust")
    print(f"Testing record light spell: {result}")


if __name__ == "__main__":
    main()
