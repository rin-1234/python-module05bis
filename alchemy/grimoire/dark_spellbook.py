"""闇の魔導書: 光の魔導書と同じ依存関係を、素朴な書き方で import する。

ファイルの先頭、dark_spell_allowed_ingredients() が定義される前に
検証器を import している。検証器はその関数を、まだ読み込み途中の
このモジュールから取り出そうとして失敗し、実験室は爆発する。
"""

# わざと先頭で import する (循環 import のデモなので壊れたままにする)
from .dark_validator import dark_validate_ingredients


def dark_spell_allowed_ingredients() -> list[str]:
    return ["bats", "frogs", "arsenic", "eyeball"]


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    validation = dark_validate_ingredients(ingredients)
    if validation.endswith(" - VALID"):
        return f"Spell recorded: {spell_name} ({validation})"
    return f"Spell rejected: {spell_name} ({validation})"
