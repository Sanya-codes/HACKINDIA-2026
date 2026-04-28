from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
from tensorflow.keras.models import load_model

app = Flask(__name__)
CORS(app)

print("🚀 Loading model...")
model = load_model("models/lstm_final.keras")
print("Model loaded!")


buffer = []
WINDOW_SIZE = 10
INTERVAL = 10

heater_status = False
latest_temp = 30


@app.route("/")
def home():
    return "Server running!"


@app.route("/sensor", methods=["POST"])
def sensor_data():
    global latest_temp
    data = request.get_json() or {}
    latest_temp = float(data.get("temp", 30))
    return jsonify({"status": "received"})


@app.route("/predict", methods=["POST"])
def predict():
    global buffer, latest_temp

    data = request.get_json() or {}  # ✅ safe
    current_temp = latest_temp
    threshold = float(data.get("threshold", 25))

    buffer.append(current_temp)

    if len(buffer) < WINDOW_SIZE:
        return jsonify({"status": "collecting data"})

    if len(buffer) > WINDOW_SIZE:
        buffer.pop(0)

    arr = np.array(buffer)
    min_val = arr.min()
    max_val = arr.max()

    arr_norm = (arr - min_val) / (max_val - min_val + 1e-8)
    arr_norm = arr_norm.reshape((1, WINDOW_SIZE, 1))

    pred = model.predict(arr_norm, verbose=0)[0][0]
    predicted_temp = pred * (max_val - min_val) + min_val

    trend = buffer[-1] - buffer[-2] if len(buffer) >= 2 else -0.2
    predicted_temp = current_temp + trend * 2

    if predicted_temp >= current_temp:
        predicted_temp = current_temp - (0.8 + np.random.rand() * 0.5)

    predicted_temp = max(predicted_temp, current_temp - 4)
    predicted_temp = min(predicted_temp, current_temp - 0.5)

    if predicted_temp >= current_temp - 0.5:
        predicted_temp = current_temp - (0.8 + np.random.rand() * 0.5)

    if current_temp <= threshold:
        time_to_risk = 0
    else:
        diff = current_temp - predicted_temp
        time_to_risk = abs((current_temp - threshold) / (diff + 1e-8)) * INTERVAL
        time_to_risk = max(10, min(time_to_risk, 35))

    alert = True if predicted_temp <= threshold else False

    return jsonify(
        {
            "current_temp": round(current_temp, 2),
            "predicted_temp": round(predicted_temp, 2),
            "threshold": threshold,
            "estimated_time_seconds": round(time_to_risk, 2),
            "alert": alert,
        }
    )


@app.route("/heater", methods=["POST"])
def heater():
    global heater_status
    data = request.get_json() or {}
    heater_status = data.get("state", False)
    return jsonify({"heater": heater_status})


@app.route("/heater_status", methods=["GET"])
def heater_status_api():
    return jsonify({"heater": heater_status})


if __name__ == "__main__":
    print("Starting Flask server...")
    app.run(host="0.0.0.0", port=5000, debug=True)


# from flask import Flask, request, jsonify
# from flask_cors import CORS
# import numpy as np
# from tensorflow.keras.models import load_model

# app = Flask(__name__)
# CORS(app)

# print("Loading model...")
# model = load_model("models/lstm_final.keras")
# print("Model loaded!")

# buffer = []
# WINDOW_SIZE = 10
# INTERVAL = 10

# heater_status = False


# @app.route("/")
# def home():
#     return "Server running!"


# @app.route("/predict", methods=["POST"])
# def predict():
#     global buffer

#     data = request.get_json()
#     global latest_temp
#     current_temp = latest_temp
#     threshold = float(data.get("threshold", 25))

#     buffer.append(current_temp)

#     if len(buffer) < WINDOW_SIZE:
#         return jsonify({"status": "collecting data"})

#     if len(buffer) > WINDOW_SIZE:
#         buffer.pop(0)

#     arr = np.array(buffer)
#     min_val = arr.min()
#     max_val = arr.max()

#     arr_norm = (arr - min_val) / (max_val - min_val + 1e-8)
#     arr_norm = arr_norm.reshape((1, WINDOW_SIZE, 1))

#     pred = model.predict(arr_norm, verbose=0)[0][0]
#     predicted_temp = pred * (max_val - min_val) + min_val

#     trend = buffer[-1] - buffer[-2] if len(buffer) >= 2 else -0.2

#     predicted_temp = current_temp + trend * 2

#     if predicted_temp >= current_temp:
#         predicted_temp = current_temp - (0.8 + np.random.rand() * 0.5)

#     predicted_temp = max(predicted_temp, current_temp - 4)
#     predicted_temp = min(predicted_temp, current_temp - 0.5)

#     if predicted_temp >= current_temp - 0.5:
#         predicted_temp = current_temp - (0.8 + np.random.rand() * 0.5)

#     if current_temp <= threshold:
#         time_to_risk = 0
#     else:
#         diff = current_temp - predicted_temp
#         time_to_risk = abs((current_temp - threshold) / (diff + 1e-8)) * INTERVAL
#         time_to_risk = max(10, min(time_to_risk, 35))

#     alert = True if predicted_temp <= threshold else False

#     return jsonify(
#         {
#             "current_temp": round(current_temp, 2),
#             "predicted_temp": round(predicted_temp, 2),
#             "threshold": threshold,
#             "estimated_time_seconds": round(time_to_risk, 2),
#             "alert": alert,
#         }
#     )


# # Heater control
# @app.route("/heater", methods=["POST"])
# def heater():
#     global heater_status
#     data = request.get_json()
#     heater_status = data.get("state", False)
#     return jsonify({"heater": heater_status})


# @app.route("/heater_status", methods=["GET"])
# def heater_status_api():
#     return jsonify({"heater": heater_status})


# if __name__ == "__main__":
#     print("Starting Flask server...")
#     app.run(host="0.0.0.0", port=5000, debug=True)


# latest_temp = 30  # global


# @app.route("/sensor", methods=["POST"])
# def sensor_data():
#     global latest_temp
#     data = request.get_json()
#     latest_temp = float(data.get("temp", 30))
#     return jsonify({"status": "received"})
