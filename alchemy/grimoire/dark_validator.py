"""闇の検証器: わざとファイルの先頭で闇の魔導書を import している。"""

# 魔導書の側も先頭でこのファイルを import しているので、ここで循環する
from .dark_spellbook import dark_spell_allowed_ingredients


def dark_validate_ingredients(ingredients: str) -> str:
    """許可された材料が 1 つでも含まれていれば VALID (大文字小文字は無視)。"""
    lowered = ingredients.lower()
    is_valid = any(
        allowed in lowered for allowed in dark_spell_allowed_ingredients()
    )
    status = "VALID" if is_valid else "INVALID"
    return f"{ingredients} - {status}"
