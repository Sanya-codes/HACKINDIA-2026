import numpy as np
import pandas as pd
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

# load data
df = pd.read_csv("data.csv")
data = df["temp"].values

# normalize
min_val = data.min()
max_val = data.max()
data = (data - min_val) / (max_val - min_val)

# create sequences
window = 10
X, y = [], []

for i in range(len(data) - window):
    X.append(data[i : i + window])
    y.append(data[i + window])

X = np.array(X)
y = np.array(y)

X = X.reshape((X.shape[0], X.shape[1], 1))

# model
model = Sequential([LSTM(64, activation="relu", input_shape=(window, 1)), Dense(1)])

model.compile(optimizer="adam", loss="mse")

# train
model.fit(X, y, epochs=15)

# save model
model.save("models/lstm_final.keras")

print("✅ Model trained and saved")
