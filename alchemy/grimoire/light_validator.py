"""光の検証器: 材料が光の魔導書で許可されているかを調べる。"""

# 先頭で import しても安全: 魔導書の側は先頭で検証器を import しないため
from .light_spellbook import light_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    """許可された材料が 1 つでも含まれていれば VALID (大文字小文字は無視)。"""
    lowered = ingredients.lower()
    is_valid = any(
        allowed in lowered for allowed in light_spell_allowed_ingredients()
    )
    status = "VALID" if is_valid else "INVALID"
    return f"{ingredients} - {status}"
