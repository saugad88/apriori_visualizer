import pandas as pd
import matplotlib.pyplot as plt
from mlxtend.frequent_patterns import apriori, association_rules

# === Load dataset ===
df = pd.read_csv("dataset.csv")
print("=== Transaction Data ===")
print(df)

# === Set Parameters ===
min_support = 0.5
min_confidence = 0.6

# === Step 1: Generate Frequent Itemsets ===
print("\n=== Frequent Itemsets (Apriori) ===")
frequent_itemsets = apriori(df, min_support=min_support, use_colnames=True)
print(frequent_itemsets)

# === Step 2: Generate Association Rules ===
rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=min_confidence)
print("\n=== Association Rules ===")
print(rules[["antecedents", "consequents", "support", "confidence", "lift"]])

# === Step 3: Step-by-Step Growth Visualization ===
print("\n=== Step-by-Step Growth ===")
for i in range(1, len(frequent_itemsets) + 1):
    subset = frequent_itemsets.iloc[:i]
    plt.barh(subset['itemsets'].astype(str), subset['support'])
    plt.xlabel("Support")
    plt.ylabel("Itemsets")
    plt.title(f"Apriori Progress - Showing first {i} itemsets")
    plt.pause(0.5)
    plt.clf()
plt.show()

# === Step 4: Final Visualizations ===
plt.figure(figsize=(8, 4))
plt.barh(frequent_itemsets['itemsets'].astype(str), frequent_itemsets['support'])
plt.xlabel("Support")
plt.ylabel("Itemsets")
plt.title("Frequent Itemsets by Support")
plt.tight_layout()
plt.show()

plt.figure(figsize=(6, 4))
plt.scatter(rules['support'], rules['confidence'], s=rules['lift'] * 50, alpha=0.6)
plt.xlabel("Support")
plt.ylabel("Confidence")
plt.title("Association Rules (size = lift)")
plt.grid(True)
plt.show()
