import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# CSV read
df = pd.read_csv("MOSFET_data2_0.05.txt", sep='\t')

# Check column names
print(df.columns.tolist())

# Data
Vg = df["Vg"].values
Id = df["Id(M1)"].values

# =========================
# LINEAR PLOT
# =========================

plt.figure(figsize=(8,6))

plt.plot(Vg, Id)

plt.xlabel("VGS (V)")
plt.ylabel("ID (A/µm)")
plt.title("ID-VGS at VDS = 50 mV")

plt.grid(True)
plt.show()


# =========================
# LOG PLOT
# =========================

plt.figure(figsize=(8,6))

plt.semilogy(Vg, np.abs(Id))

plt.xlabel("VGS (V)")
plt.ylabel("|ID| (A/µm)")
plt.title("ID-VGS at VDS = 50 mV — Log Scale")

plt.grid(True, which="both")
plt.show()