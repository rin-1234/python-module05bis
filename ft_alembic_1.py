# "import alchemy" で、パッケージの窓口 (alchemy/__init__.py) を通る
import alchemy

print("=== Alembic 1 ===")
print("Accessing the alchemy module using 'import alchemy'")
print(f"Testing create_air: {alchemy.create_air()}")
print("Now show that not all functions can be reached")
print("This will raise an exception!")
# flush=True: トレースバック (stderr) より先にこの行を確実に表示させる
print("Testing the hidden create_earth: ", end="", flush=True)
# わざと失敗させている: __init__.py が create_earth を公開していないので、
# 実行時は AttributeError、mypy でもエラーになる (仕様どおり)。
print(f"{alchemy.create_earth()}")
