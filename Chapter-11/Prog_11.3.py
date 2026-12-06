import pandas as pd

data = pd.read_csv("gene_expression.csv")
data["FoldChange"] = data["Disease"] / data["Normal"]

targets = data[data["FoldChange"] > 2]
print(targets.head())
