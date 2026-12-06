import numpy as np

ligands = 1000
scores = -np.random.uniform(5,15,ligands)

top = np.argsort(scores)[:10]
print(top)
