
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================
# CHANGE ONLY THESE FILE NAMES
# ==========================================

FILE1 = "S5 Vd=0.4 vth0.txt"
FILE2 = "S5 Vg=1.1 vth0.txt"

# Graph titles
TITLE1 = "Transfer Characteristics (Vd = 0.4 V)"
TITLE2 = "Output Characteristics (Vg = 1.1 V)"

# ==========================================
# FUNCTION TO READ LTSPICE TEXT FILE
# ==========================================

def read_ltspice(filename):

    lines = Path(filename).read_text().splitlines()

    x_label, y_label = lines[0].split()
    datasets = []
    x_data = []
    y_data = []
    step_name = "Default"

    def save_data():
        if x_data:
            datasets.append((
                step_name,
                np.array(x_data),
                np.array(y_data)
            ))

    for line in lines[1:]:

        line = line.strip()

        if not line:
            continue

        if line.startswith("Step Information:"):
            save_data()

            x_data = []
            y_data = []

            step_name = line.replace(
                "Step Information:", ""
            ).strip()

        else:
            values = line.split()

            if len(values) >= 2:
                try:
                    x_data.append(float(values[0]))
                    y_data.append(float(values[1]))
                except ValueError:
                    continue

    save_data()

    return x_label, y_label, datasets


# ==========================================
# READ BOTH FILES
# ==========================================

x1, y1, data1 = read_ltspice(FILE1)
x2, y2, data2 = read_ltspice(FILE2)


# ==========================================
# SIDE-BY-SIDE PLOTTING
# ==========================================

fig, ax = plt.subplots(1, 2, figsize=(14, 5))

# LEFT GRAPH
for step, x, y in data1:
    ax[0].plot(x, y, linewidth=2, label=step)

ax[0].set_title(TITLE1, fontsize=13)
ax[0].set_xlabel(x1 + " (V)", fontsize=12)
ax[0].set_ylabel(y1 + " (A)", fontsize=12)
ax[0].grid(True, linestyle="--", alpha=0.5)
ax[0].legend()
ax[0].ticklabel_format(axis="y", style="sci", scilimits=(0, 0))


# RIGHT GRAPH
for step, x, y in data2:
    ax[1].plot(x, y, linewidth=2, label=step)

ax[1].set_title(TITLE2, fontsize=13)
ax[1].set_xlabel(x2 + " (V)", fontsize=12)
ax[1].set_ylabel(y2 + " (A)", fontsize=12)
ax[1].grid(True, linestyle="--", alpha=0.5)
ax[1].legend()
ax[1].ticklabel_format(axis="y", style="sci", scilimits=(0, 0))


# ==========================================
# FINAL SETTINGS
# ==========================================

plt.tight_layout()

plt.savefig("LTspice_Comparison.png", dpi=300)

plt.show()
