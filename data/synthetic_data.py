import pandas as pd
import numpy as np

np.random.seed(42)
n_samples = 1000
data = {
    "Frequency": np.random.uniform(50, 2000, n_samples),
    "Angle_of_Attack": np.random.uniform(-5, 15, n_samples),
    "Chord_Length": np.random.uniform(0.1, 2.0, n_samples),
    "Free_Stream_Velocity": np.random.uniform(10, 50, n_samples),
    "Suction_Side_Displacement_Thickness": np.random.uniform(0.001, 0.05, n_samples),
    "Sound_Pressure_Level": np.random.uniform(80, 120, n_samples)
}

df = pd.DataFrame(data)
import os

# Create the output directory if it doesn't exist
os.makedirs("/app/data", exist_ok=True)

# Save the file to the correct location
df.to_csv("/app/data/airfoil_noise.csv", index=False)
print("تم إنشاء بيانات /app/data/airfoil_noise.csv بنجاح!")