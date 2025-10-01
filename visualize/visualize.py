import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/airfoil_noise.csv")
summary = df.groupby("Frequency")["Sound_Pressure_Level"].mean()
summary.plot(kind="line", figsize=(12,6))
plt.title("متوسط مستوى الضوضاء حسب التردد")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Sound Pressure Level (dB)")
plt.grid(True)
plt.show()