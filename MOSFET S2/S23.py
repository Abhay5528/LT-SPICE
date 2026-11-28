
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import re

filename = "MOSFET_data3.txt"

# Read LTspice exported file
records = []
current_vgs = None

with open(filename, "r") as f:
    for line in f:
        line = line.strip()

        # Find step information, e.g. Vgs=300m
        match = re.search(r"Vgs\s*=\s*([0-9.eE+-]+)\s*(m|u|n)?", line, re.I)

        if match:
            value = float(match.group(1))
            unit = match.group(2)

            if unit == "m":
                value *= 1e-3
            elif unit == "u":
                value *= 1e-6
            elif unit == "n":
                value *= 1e-9

            current_vgs = value
            continue

        # Skip headers and other non-numeric lines
        parts = line.split()

        if len(parts) >= 2 and current_vgs is not None:
            try:
                vd = float(parts[0])
                id_current = float(parts[1])

                records.append([current_vgs, vd, id_current])
            except ValueError:
                continue

# Create DataFrame
df = pd.DataFrame(records, columns=["Vgs", "Vd", "Id"])

if df.empty:
    raise ValueError(
        "No data found. Check the TXT file format and filename."
    )

print("VGS values found:", sorted(df["Vgs"].unique()))

# Plot output conductance
plt.figure(figsize=(9, 6))

for vgs in sorted(df["Vgs"].unique()):
    data = df[df["Vgs"] == vgs].sort_values("Vd")

    vds = data["Vd"].to_numpy()
    id_current = data["Id"].to_numpy()

    # gd = dID/dVDS, in Siemens
    gd = np.gradient(id_current, vds)

    # Convert S to mA/V
    gd_mA_per_V = gd * 1000

    plt.plot(vds, gd_mA_per_V, label=f"VGS = {vgs:.1f} V")

plt.xlabel("VDS (V)")
plt.ylabel("gd (mA/V)")
plt.title("Output Conductance vs VDS")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("S3_gd.png", dpi=300)
plt.show()

# Calculate gd and ro at the highest VGS
highest_vgs = df["Vgs"].max()
data = df[df["Vgs"] == highest_vgs].sort_values("Vd")

vds = data["Vd"].to_numpy()
id_current = data["Id"].to_numpy()

gd = np.gradient(id_current, vds)  # Siemens

# Use the last point as the approximate saturation-region value
gd_sat = gd[-1]

print(f"\nHighest VGS = {highest_vgs:.1f} V")
print(f"VDS at last point = {vds[-1]:.4f} V")
print(f"gd = {gd_sat * 1000:.6f} mA/V")

if gd_sat > 0:
    ro_kohm = 1 / gd_sat / 1000
    print(f"ro = {ro_kohm:.6f} kOhm")
else:
    print("Cannot calculate positive output resistance from this gd value.")
