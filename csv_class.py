import pandas as pd

df = pd.read_csv("data/vendas_proj.csv")
df_filtrado = df[df['estado'] == 'SP']

print(df_filtrado)