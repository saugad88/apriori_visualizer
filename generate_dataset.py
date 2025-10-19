import pandas as pd
import numpy as np

# Number of transactions (rows)
n_transactions = 5000  # you can make this 10000+ if you want

# List of items (columns)
items = ["milk", "bread", "butter", "eggs", "apples", "cheese", "yogurt",
         "cereal", "juice", "cookies", "chocolate", "coffee", "tea", "rice", "pasta"]

# Generate random 0/1 values (1 means item bought)
np.random.seed(42)
data = np.random.choice([0, 1], size=(n_transactions, len(items)), p=[0.7, 0.3])

# Create DataFrame
df = pd.DataFrame(data, columns=items)

# Save to CSV
df.to_csv("dataset.csv", index=False)
print(f"✅ Generated dataset.csv with {n_transactions} transactions and {len(items)} items.")
