const BASE_URL = "http://10.167.43.99:5000";

async function fetchData() {
    try {
        const res = await fetch(`${BASE_URL}/predict`, {
            method: "POST"
        });

        const data = await res.json();

        if (data.status) {
            document.getElementById("status").innerText = "Collecting data...";
            return;
        }

        document.getElementById("temp").innerText = data.current_temp + " °C";
        document.getElementById("pred").innerText = data.predicted_temp + " °C";
        document.getElementById("time").innerText =
            Math.round(data.estimated_time_seconds) + " sec";

        const status = document.getElementById("status");

        if (data.alert) {
            status.innerText = "FREEZE RISK DETECTED";
            status.style.color = "#ff4d4d";
            document.body.style.background = "linear-gradient(135deg, #8b0000, #ff4d4d)";
        } else {
            status.innerText = "SYSTEM SAFE";
            status.style.color = "#00ff99";
            document.body.style.background = "linear-gradient(135deg, #0f2027, #203a43)";
        }

    } catch (err) {
        console.log(err);
    }
}

// heater button
async function turnOnHeater() {
    await fetch(`${BASE_URL}/heater`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ state: true })
    });

    document.getElementById("status").innerText = "HEATER ACTIVATED";
}

setInterval(fetchData, 2000);











// let currentTemp = 30;

// // simulate temp (UI demo only)
// function simulateTemp() {
//     let drop = Math.random() * 0.3;
//     let noise = (Math.random() - 0.5) * 0.2;
//     currentTemp = currentTemp - drop + noise;
// }

// async function fetchData() {
//     try {
//         simulateTemp();

//         const res = await fetch("http://127.0.0.1:5000/predict", {
//             method: "POST",
//             headers: { "Content-Type": "application/json" },
//             body: JSON.stringify({
//                 temp: currentTemp,
//                 threshold: 25
//             })
//         });

//         const data = await res.json();

//         if (data.status) {
//             document.getElementById("status").innerText = "Collecting data...";
//             return;
//         }

//         document.getElementById("temp").innerText = data.current_temp;
//         document.getElementById("pred").innerText = data.predicted_temp;

//         document.getElementById("time").innerText =
//             Math.round(data.estimated_time_seconds) + " sec";

//         if (data.alert) {
//             document.getElementById("status").innerText =
//                 "🚨 Risk Incoming!";
//             document.body.style.background = "#ff4d4d";
//         } else {
//             document.getElementById("status").innerText = "🟢 Safe";
//             document.body.style.background = "#1e1e2f";
//         }

//     } catch (err) {
//         console.log(err);
//     }
// }

// // 🔥 heater button
// async function turnOnHeater() {
//     await fetch("http://127.0.0.1:5000/heater", {
//         method: "POST",
//         headers: { "Content-Type": "application/json" },
//         body: JSON.stringify({ state: true })
//     });

//     alert("Heater ON signal sent!");
// }

// setInterval(fetchData, 2000);