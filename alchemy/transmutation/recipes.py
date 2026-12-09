"""実験室のあちこちにある元素と薬を組み合わせるレシピ。"""

# 絶対 import: プロジェクトのルートからの完全なパスで指定する
from alchemy.elements import create_air
from elements import create_fire

# 相対 import: 1 つ上の階層 (alchemy パッケージ) から読み込む
from ..potions import strength_potion


def lead_to_gold() -> str:
    return ("Recipe transmuting Lead to Gold: "
            f"brew '{create_air()}' and '{strength_potion()}' "
            f"mixed with '{create_fire()}'")
