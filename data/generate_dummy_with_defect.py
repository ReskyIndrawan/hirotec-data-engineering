import pandas as pd
import numpy as np
import os, random

# Load existing production dataset
inp_path = "data/dummy.csv"
if not os.path.exists(inp_path):
    raise FileNotFoundError(
        "data/dummy.csv not found - please ensure the base file exists."
    )

df = pd.read_csv(inp_path)


# ---Defect probabilitas (marginal)---
p_leak = 0.03  # 3% leak test fail
p_dim = 0.02  # 2% dimensional fail
p_crk = 0.0125  # 1.25% micro-crack fail

# Joint probabilitas assuming independence
p_all = p_leak * p_dim * p_crk  # all three
p_ld = p_leak * p_dim * (1 - p_crk)  # leak + dim only
p_lc = p_leak * p_crk * (1 - p_dim)  # leak + crack only
p_dc = p_dim * p_crk * (1 - p_leak)  # dim + crack only
p_l = p_leak * (1 - p_dim) * (1 - p_crk)  # leak only
p_d = p_dim * (1 - p_leak) * (1 - p_crk)  # leak only
p_c = p_crk * (1 - p_dim) * (1 - p_leak)  # leak only
p_ok = 1 - (p_all + p_ld + p_lc + p_dc + p_l + p_d + p_c)  # no defect

probs = [p_all, p_ld, p_lc, p_dc, p_l, p_d, p_c, p_ok]
labels = [
    "AllThree",
    "Leak+Dimensional",
    "Leak+MicroCrack",
    "Dimensional+MicroCrack",
    "Leak",
    "Dimensional",
    "MicroCrack",
    "No Defect",
]

# Check sum to ~1
assert abs(sum(probs) - 1) < 1e-6, "Probabilities do not sum to 1!"

np.random.seed(123)
random.seed(123)

df["Defect_Category"] = np.random.choice(labels, size=len(df), p=probs)

# Boolean columns for each fail type

df["Leak_Fail"] = df["Defect_Category"].str.contains("Leak")
df["Dimension_Fail"] = df["Defect_Category"].str.contains("Dimensional")
df["MicroCrackFail"] = df["Defect_Category"].str.contains("MicroCrack")

# Save Augmented Dataset
out_path = "data/dummy_with_defects.csv"
df.to_csv(out_path, index=False)
