
import pandas as pd
import matplotlib.pyplot as plt

files = [
    ("S2 Vd=50m.txt", "Normal", 0),
    ("S4 Vd=50m u=0.txt", "UA=UB=0", 0),
    ("S4 Vd=50m vsat.txt", "VSAT x100", 0),
    ("S2 Vd=1.1.txt", "Normal", 1),
    ("S4 Vd=1.1 u=0.txt", "UA=UB=0", 1),
    ("S4 Vd=1.1 vsat.txt", "VSAT x100", 1)
]

fig, ax = plt.subplots(1, 2, figsize=(13, 5))

for file, label, plot_no in files:
    df = pd.read_csv(file, sep=r"\s+", skiprows=1,
                     names=["Vg", "Id"])

    ax[plot_no].plot(df["Vg"], df["Id"]*1000, label=label)

ax[0].set_title("ID-VG at VDS = 50 mV")
ax[1].set_title("ID-VG at VDS = 1.1 V")

for a in ax:
    a.set_xlabel("VG (V)")
    a.set_ylabel("ID (mA)")
    a.legend()
    a.grid(True)

plt.tight_layout()
plt.savefig("S4_Overlay.png", dpi=300)
plt.show()
