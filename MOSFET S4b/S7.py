
import pandas as pd
import matplotlib.pyplot as plt

# Read LTspice output data
data = pd.read_csv(
    "ques_S7.txt",
    sep=r"\s+",
    skiprows=1,
    names=["Vin", "Vout"]
)

# Plot Vout versus Vin
plt.figure(figsize=(9, 6))
plt.plot(data["Vin"], data["Vout"], linewidth=2)

plt.xlabel("Input Voltage Vin (V)", fontsize=12)
plt.ylabel("Output Voltage Vout (V)", fontsize=12)
plt.title("CMOS Inverter: Vout vs Vin", fontsize=14)

plt.xlim(0, 1.1)
plt.ylim(0, 1.1)
plt.xticks([i/10 for i in range(12)])
plt.yticks([i/10 for i in range(12)])
plt.grid(True, linestyle="--", alpha=0.6)

plt.tight_layout()
plt.show()
