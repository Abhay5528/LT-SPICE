
import pandas as pd
import matplotlib.pyplot as plt

# Exported LTspice data files
# File 1: VDS = 0.4 V, sweep VGS
# File 2: VGS = 0.9 V, sweep VDS

file_vg = "S6 at Vg=0.9.txt"
file_vd = "S6 at Vd=0.4.txt"

# Read data (tab-separated or whitespace-separated)
vg_data = pd.read_csv(file_vg, sep=r"\s+")
vd_data = pd.read_csv(file_vd, sep=r"\s+")

# Convert current from A to microampere
vg_data["Id_uA"] = vg_data["Id(M1)"] * 1e6
vd_data["Id_uA"] = vd_data["Id(M1)"] * 1e6

# Create side-by-side plots
fig, ax = plt.subplots(1, 2, figsize=(13, 5))

# Left: ID vs VGS at VDS = 0.4 V
ax[0].plot(vg_data["Vg"], vg_data["Id(M1)"], linewidth=2)
ax[0].set_xlabel("Gate Voltage VGS (V)")
ax[0].set_ylabel("Drain Current ID (µA)")
ax[0].set_title("ID vs VGS (VDS = 0.4 V)")
ax[0].grid(True, linestyle="--", alpha=0.6)

# Right: ID vs VDS at VGS = 0.9 V
ax[1].plot(vd_data["Vd"], vd_data["Id(M1)"], linewidth=2)
ax[1].set_xlabel("Drain Voltage VDS (V)")
ax[1].set_ylabel("Drain Current ID (µA)")
ax[1].set_title("ID vs VDS (VGS = 0.9 V)")
ax[1].grid(True, linestyle="--", alpha=0.6)

plt.tight_layout()
plt.show()
