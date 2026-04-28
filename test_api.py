import requests
import time

URL = "http://127.0.0.1:5000/predict"

temp = 30

for i in range(20):
    # simulate temp drop
    temp -= 0.5

    response = requests.post(URL, json={"temp": temp, "threshold": 25})

    try:
        data = response.json()
        print("Status Code:", response.status_code)
        print("Response:", data)
    except:
        print("Raw Response:", response.text)

    print("------")
    time.sleep(1)
