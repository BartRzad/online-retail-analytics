import pandas as pd

file_path = "data/raw/Online Retail.xlsx"

df = pd.read_excel(file_path)

# chce policzyc ile jest wartosci null w kolumnie CustomerID dla kazdego Country

import pandas as pd

file_path = "data/raw/Online Retail.xlsx"
df = pd.read_excel(file_path)

print(df["Description"].isna().sum())