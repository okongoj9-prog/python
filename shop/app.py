import pandas as pd
# pip install openpyxl
df = pd.read_excel(
    "willy.xlsx",
    sheet_name="2024",
    skiprows=3,
    usecols="A:D",
    skipfooter=1,
)
df.head()
df.tail()
df["Revenue"].sum()

