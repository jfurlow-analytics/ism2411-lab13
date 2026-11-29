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

# Exercise 3: Sort by revenue while retaining the original row indices
top_five = df.sort_values("revenue", ascending=False).head(5)
print("\nTop five orders by revenue:")
print(top_five)

# Exercise 4: Filter for South orders with revenue over $1,000
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print("\nSouth order count over $1,000:", len(big_south))
print(big_south.head())

# Exercise 5: Calculate revenue per unit for each order
df["per_unit"] = df["revenue"] / df["quantity"]
print("\nFirst five orders with per-unit revenue:")
print(df.head())
print("Mean per-unit price:", df["per_unit"].mean())

# Exercise 6: List the regions and their order counts
print("\nUnique regions:", df["region"].unique())
print("Order counts by region:")
print(df["region"].value_counts())

# Exercise 7: Select only the three columns needed for this view
sales_view = df[["region", "product", "revenue"]]
print("\nSelected columns shape:", sales_view.shape)

# Exercise 8: Export the full DataFrame and verify the saved header
df.to_csv("data/explored.csv", index=False)
with open("data/explored.csv", encoding="utf-8") as exported_file:
    print("\nSaved header:", exported_file.readline().strip())
