# grimoire パッケージの窓口 (__init__.py) を通して光の呪文を記録する
from alchemy import grimoire

print("=== Kaboom 0 ===")
print("Using grimoire module directly")
print("Testing record light spell: "
      f"{grimoire.light_spell_record('Fantasy', 'Earth, wind and fire')}")
