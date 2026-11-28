
import re
import numpy as np
import matplotlib.pyplot as plt

def read_data(filename):
    curves = []
    x, y, label = [], [], None

    with open(filename) as f:
        for line in f:
            if "Step Information" in line:
                if x:
                    curves.append((x, y, label))
                x, y = [], []
                match = re.search(r'Pvth0=([\d.]+)(m?)', line, re.I)
                label = "VTH0 = " + match.group(1) + (
                    " mV" if match.group(2) else " V"
                ) if match else line.strip()

            else:
                try:
                    a, b = map(float, line.split()[:2])
                    x.append(a)
                    y.append(b * 1000)  # A to mA
                except ValueError:
                    pass

    if x:
        curves.append((x, y, label))

    return curves

fig, ax = plt.subplots(1, 2, figsize=(13, 5))

files = [
    ("S5 Vd=0.4 vth0.txt", "ID-VG at VDS = 0.4 V"),
    ("S5 Vg=1.1 vth0.txt", "ID-VD at VGS = 1.1 V")
]

for i, (filename, title) in enumerate(files):
    for x, y, label in read_data(filename):
        ax[i].plot(x, y, label=label)

    ax[i].set_title(title)
    ax[i].set_xlabel("VGS (V)" if i == 0 else "VDS (V)")
    ax[i].set_ylabel("ID (mA)")
    ax[i].grid(True)
    ax[i].legend(fontsize=8)

plt.tight_layout()
plt.savefig("S5_Exp1.png", dpi=300)
plt.show()
