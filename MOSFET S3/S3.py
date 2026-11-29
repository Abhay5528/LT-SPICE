
import re
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = []
vg = None

with open("S3 _Vgs.txt") as f:
    for line in f:
        if "Step Information" in line:
            m = re.search(r'=\s*([\d.]+)(m?)', line)
            vg = float(m.group(1)) / (1000 if m.group(2) == "m" else 1)
        elif vg is not None:
            try:
                vd, ids = map(float, line.split())
                data.append([vg, vd, ids])
            except ValueError:
                pass

df = pd.DataFrame(data, columns=["VGS", "VDS", "ID"])
print("Data points:", len(df))

for vg, d in df.groupby("VGS"):
    plt.plot(d.VDS, d.ID, label=f"VGS={vg} V")
    gd = np.gradient(d.ID, d.VDS)
    print(f"VGS={vg} V, ro={1/np.mean(gd[-20:]):.4g} kOhm")

plt.xlabel("VDS (V)")
plt.ylabel("ID (mA)")
plt.title("S3: Output Characteristics")
plt.legend()
plt.grid()
plt.tight_layout()
plt.show()
