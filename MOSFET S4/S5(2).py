
import numpy as np
import matplotlib.pyplot as plt

def read_file(filename):
    curves = []
    x, y = [], []
    label = "Curve"

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if "Step Information:" in line:
                if x:
                    curves.append((x, y, label))
                    x, y = [], []
                label = line.split("Step Information:")[1].strip()

            else:
                parts = line.split()
                if len(parts) >= 2:
                    try:
                        x.append(float(parts[0]))
                        y.append(float(parts[1]))
                    except ValueError:
                        continue

    if x:
        curves.append((x, y, label))

    return curves


# Read both files
vg_curves = read_file("S5 Vd=0.4 LINT.txt")
vd_curves = read_file("S5 Vg=1.1 LINT.txt")

# Create two graphs side by side
fig, ax = plt.subplots(1, 2, figsize=(13, 5))

# Graph 1: ID-VG at VDS = 0.4 V
for x, y, label in vg_curves:
    ax[0].plot(x, np.array(y) * 1000, label=label)

ax[0].set_title("ID-VG at VDS = 0.4 V")
ax[0].set_xlabel("VGS (V)")
ax[0].set_ylabel("ID (mA)")
ax[0].grid(True)
ax[0].legend(fontsize=8)

# Graph 2: ID-VD at VGS = 1.1 V
for x, y, label in vd_curves:
    ax[1].plot(x, np.array(y) * 1000, label=label)

ax[1].set_title("ID-VD at VGS = 1.1 V")
ax[1].set_xlabel("VDS (V)")
ax[1].set_ylabel("ID (mA)")
ax[1].grid(True)
ax[1].legend(fontsize=8)


plt.tight_layout()
plt.savefig("S5_Exp2.png", dpi=300)
plt.show()
