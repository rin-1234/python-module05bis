"""grimoire パッケージ: 光の魔導書だけを公開する。

闇の魔導書はここでは import しない。import すると循環 import が
起きて、パッケージ全体 (ft_kaboom_0.py も含めて) が爆発してしまう。
"""

from .light_spellbook import light_spell_allowed_ingredients
from .light_spellbook import light_spell_record
from .light_validator import validate_ingredients

__all__ = [
    "light_spell_allowed_ingredients",
    "light_spell_record",
    "validate_ingredients",
]
