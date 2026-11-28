
import pandas as pd
import matplotlib.pyplot as plt

# Read both CSV files
data1 = pd.read_csv("q5b.csv")  # Id-Vg at Vds = 0.4 V
data2 = pd.read_csv("q6c.csv")  # Id-Vd at Vgs = 0.9 V

# Convert drain current from A to microampere
Id1 = data1["Id"] * 1e6
Id2 = data2["Id"] * 1e6

# Create two graphs side by side
fig, ax = plt.subplots(1, 2, figsize=(13, 5))

# Graph 1: Id vs Vg
ax[0].plot(data1["Vg"], Id1, linewidth=2)
ax[0].set_xlabel("Gate Voltage VGS (V)")
ax[0].set_ylabel("Drain Current ID (µA)")
ax[0].set_title("ID vs VGS (VDS = 0.4 V)")
ax[0].grid(True, linestyle="--", alpha=0.6)

# Graph 2: Id vs Vd
# In q6c.csv, the first column is named Vg,
# but use its values as VDS for this plot.
ax[1].plot(data2["Vg"], Id2, linewidth=2)
ax[1].set_xlabel("Drain Voltage VDS (V)")
ax[1].set_ylabel("Drain Current ID (µA)")
ax[1].set_title("ID vs VDS (VGS = 0.9 V)")
ax[1].grid(True, linestyle="--", alpha=0.6)

plt.tight_layout()
plt.show()
