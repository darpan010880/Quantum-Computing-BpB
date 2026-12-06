import numpy as np
import pandas as pd

np.random.seed(0)

ligands = 20

classical_score = -np.random.uniform(6,10,ligands)
quantum_refined = classical_score - np.random.uniform(0,1,ligands)

df = pd.DataFrame({
"Ligand": [f"L{i}" for i in range(ligands)],
"DockingScore": classical_score,
"QuantumRefinedEnergy": quantum_refined
})

print(df.sort_values("QuantumRefinedEnergy").head())
