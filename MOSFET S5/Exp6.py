
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from io import StringIO

# =========================
# FILE NAMES (Change here)
# =========================

folder = Path(__file__).resolve().parent

file1 = folder / "S5 Vd=0.4 Wdraw.txt"
file2 = folder / "S5 Vg=1.1 Wdraw.txt"


# =========================
# READ LTSPICE DATA
# =========================

def read_data(filename):

    lines = filename.read_text().splitlines()
    columns = lines[0].split()

    datasets = []
    rows = []
    step_name = "Data"

    for line in lines[1:]:

        if line.startswith("Step Information:"):

            if rows:
                df = pd.read_csv(
                    StringIO("\n".join(rows)),
                    sep=r'\s+',
                    names=columns
                )
                datasets.append((step_name, df))
                rows = []

            step_name = line.replace(
                "Step Information:", ""
            ).strip()

        elif line.strip():
            rows.append(line)

    if rows:
        df = pd.read_csv(
            StringIO("\n".join(rows)),
            sep=r'\s+',
            names=columns
        )
        datasets.append((step_name, df))

    return datasets


# =========================
# READ BOTH FILES
# =========================

data1 = read_data(file1)
data2 = read_data(file2)


# =========================
# SIDE BY SIDE PLOTS
# =========================

fig, ax = plt.subplots(1, 2, figsize=(14, 6))

# GRAPH 1: ID vs VGS

for name, df in data1:

    Vg = df["Vg"].values
    Id = df["Id(M1)"].values * 1000  # A to mA

    ax[0].plot(Vg, Id, label=name)

ax[0].set_xlabel("VGS (V)")
ax[0].set_ylabel("ID (mA)")
ax[0].set_title("ID-VGS at VDS = 0.4 V")
ax[0].grid(True)
ax[0].legend()


# GRAPH 2: ID vs VDS

for name, df in data2:

    Vd = df["Vd"].values
    Id = df["Id(M1)"].values * 1000  # A to mA

    ax[1].plot(Vd, Id, label=name)

ax[1].set_xlabel("VDS (V)")
ax[1].set_ylabel("ID (mA)")
ax[1].set_title("ID-VDS at VGS = 1.1 V")
ax[1].grid(True)
ax[1].legend()


plt.tight_layout()
plt.show()
