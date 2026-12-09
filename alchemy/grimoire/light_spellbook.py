"""光の魔導書: 使ってよい材料の一覧と、呪文の記録。

魔導書と検証器はお互いを必要としている。
検証器はファイルの先頭で魔導書を import するが、魔導書は
light_spell_record() の中で初めて検証器を import する。
呪文を記録する時点では両方のモジュールが読み込み済みなので、
循環しても壊れない。
"""


def light_spell_allowed_ingredients() -> list[str]:
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str) -> str:
    # 関数の中で import する (遅延 import): これが循環を回避する設計判断
    from .light_validator import validate_ingredients

    validation = validate_ingredients(ingredients)
    if validation.endswith(" - VALID"):
        return f"Spell recorded: {spell_name} ({validation})"
    return f"Spell rejected: {spell_name} ({validation})"
