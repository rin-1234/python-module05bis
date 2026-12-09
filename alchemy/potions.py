"""4 つの基本元素から作る薬。"""

# 火と水はパッケージの外 (ルートの elements.py) にあるので絶対 import
from elements import create_fire, create_water

# 土と空気は同じパッケージ内 (alchemy/elements.py) にあるので相対 import
from .elements import create_air, create_earth


def healing_potion() -> str:
    return (f"Healing potion brewed with '{create_earth()}' "
            f"and '{create_air()}'")


def strength_potion() -> str:
    return (f"Strength potion brewed with '{create_fire()}' "
            f"and '{create_water()}'")
