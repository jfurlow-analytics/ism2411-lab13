# Self-Assessment
# 1. A boolean filter asks a yes-or-no question about every row. Pandas keeps
#    the rows where the answer is yes, such as orders from the South region.
#
# 2. df["revenue"] returns a one-dimensional Series. df[["revenue"]] returns
#    a one-column DataFrame, which matters when the next step expects a table
#    with both rows and columns.
#
# 3. I would choose pandas because I can run the same script on the next sales
#    export and get the same analysis without repeating the steps by hand.

import pandas as pd

# Exercise 1: Load and inspect the DataFrame
df = pd.read_csv("data/retail_sales.csv")
print("First five orders:")
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("Data types:")
print(df.dtypes)

# Exercise 2: Filter by region
south = df[df["region"] == "South"]
print("\nSouth order count:", len(south))
print(south.head())
