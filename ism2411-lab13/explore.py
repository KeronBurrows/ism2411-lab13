
# ISM2411 Lab 13 — First DataFrame — Retail Sales Explorer
# Name: Keron Burrows

# SELF-ASSESSMENT
#
# 1. A boolean filter checks whether each row meets a condition.
#    It returns only the rows where the condition is True.
#
# 2. df["revenue"] returns a Series (one-dimensional).
#    df[["revenue"]] returns a DataFrame (two-dimensional).
#    This matters when working with functions that require a DataFrame.
#
# 3. Pandas makes it easy to filter, analyze, manipulate,
#    and process large datasets efficiently using Python.

import pandas as pd

# EXERCISE 1 — Load it
print("\nEXERCISE 1 — Load it")

df = pd.read_csv('data/retail_sales.csv')

print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("Data types:")
print(df.dtypes)


# EXERCISE 2 — Filter by region
print("\nEXERCISE 2 — Filter by region")

south = df[df['region'] == 'South']

print("South row count:", len(south))
print(south.head())


# EXERCISE 3 — Top 5 by revenue
print("\nEXERCISE 3 — Top 5 by revenue")

top5 = df.sort_values('revenue', ascending=False).head(5)

print(top5)


# EXERCISE 4 — Two-condition filter
print("\nEXERCISE 4 — Two-condition filter")

big_south = df[
    (df['region'] == 'South') &
    (df['revenue'] > 1000)
]

print("Big South row count:", len(big_south))
print(big_south.head())


# EXERCISE 5 — A new column
print("\nEXERCISE 5 — A new column")

df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())
print("Mean per-unit price:", df['per_unit'].mean())


# EXERCISE 6 — Unique values
print("\nEXERCISE 6 — Unique values")

print(df['region'].unique())
print(df['region'].value_counts())


# EXERCISE 7 — Select columns
print("\nEXERCISE 7 — Select columns")

selected = df[['region', 'product', 'revenue']]

print(selected.shape)
print(selected.head())


# EXERCISE 8 — Save
print("\nEXERCISE 8 — Save")

df.to_csv('data/explored.csv', index=False)

print("Successfully saved data/explored.csv")
