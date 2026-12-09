"""alchemy パッケージ: ここに書いたものだけが外から見える窓口になる。"""

from .elements import create_air

# create_air は外に公開するためだけに import している。
# __all__ にそう明記すると、flake8 (F401: 未使用の import) と mypy が納得する。
# create_earth はここに書かないので、alchemy.create_earth では呼べない。
__all__ = ["create_air"]
