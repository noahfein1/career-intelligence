import pandas as pd

df = pd.read_csv("data/raw/postings.csv")

print(df.columns)
print(df.head())
print(df.shape)