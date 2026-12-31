import pandas as pd
from pathlib import Path

file_path = Path(__file__).parent / "sample_data.csv"
df = pd.read_csv(file_path)
print(df)
print(df.info())
print('Duplicate rows in dataframe:', df.duplicated())
duplicate_rows=df[df.duplicated()]
print('duplicate rows:', duplicate_rows)
print(df.tail())
print(df.shape)
print(df.head())

orders= pd.read_excel("Revision/H+ Sport Orders.xlsx")
print(orders.head() )