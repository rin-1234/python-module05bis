# "import ..." の形で、サブパッケージ内の recipes.py まで直接読み込む
import alchemy.transmutation.recipes

print("=== Transmutation 0 ===")
print("Using file alchemy/transmutation/recipes.py directly")
print("Testing lead to gold: "
      f"{alchemy.transmutation.recipes.lead_to_gold()}")
