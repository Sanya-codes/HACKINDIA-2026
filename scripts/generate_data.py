import numpy as np
import pandas as pd

temps = []
temp = 30

for i in range(1500):
    temp -= np.random.uniform(0.01, 0.03)
    temp += np.random.uniform(-0.1, 0.1)

    if i % 200 == 0:
        temp += np.random.uniform(1, 2)

    temps.append(temp)

df = pd.DataFrame({"temp": temps})
df.to_csv("data.csv", index=False)

print("Dataset created")
