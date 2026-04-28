#include <ESP8266WiFi.h>
#include <ESP8266HTTPClient.h>
#include <OneWire.h>
#include <DallasTemperature.h>

// Wifi
const char *ssid = "HACKINDIA";
const char *password = "Hackindia##2026";

const char *server = "http://10.167.43.99:5000/sensor";

#define ONE_WIRE_BUS D4 // GPIO2 (NodeMCU D4)

OneWire oneWire(ONE_WIRE_BUS);
DallasTemperature sensors(&oneWire);

void setup()
{
  Serial.begin(115200);

  // Start sensor
  sensors.begin();

  // Connect WiFi
  WiFi.begin(ssid, password);
  Serial.print("Connecting to WiFi");

  while (WiFi.status() != WL_CONNECTED)
  {
    delay(500);
    Serial.print(".");
  }

  Serial.println("\n✅ WiFi Connected!");
}

void loop()
{

  // Read temperature
  sensors.requestTemperatures();
  float temp = sensors.getTempCByIndex(0);

  Serial.print("Temp: ");
  Serial.println(temp);

  // Send to server
  if (WiFi.status() == WL_CONNECTED)
  {

    WiFiClient client;
    HTTPClient http;

    http.begin(client, server);
    http.addHeader("Content-Type", "application/json");

    String json = "{\"temp\": " + String(temp) + "}";

    int httpCode = http.POST(json);

    Serial.print("Response: ");
    Serial.println(httpCode);

    http.end();
  }

  delay(2000); // send every 2 sec
}

// #include <ESP8266WiFi.h>
// #include <ESP8266HTTPClient.h>
// #include <OneWire.h>
// #include <DallasTemperature.h>
// #include <Wire.h>
// #include <LiquidCrystal_I2C.h>

// // WiFi
// const char* ssid = "HACKINDIA";
// const char* password = "Hackindia##2026";

// // Server
// const char* predictURL = "http://192.168.1.5:5000/predict";
// const char* heaterURL  = "http://192.168.1.5:5000/heater_status";

// // Sensor
// #define ONE_WIRE_BUS D4
// OneWire oneWire(ONE_WIRE_BUS);
// DallasTemperature sensors(&oneWire);

// // LCD
// LiquidCrystal_I2C lcd(0x27, 16, 2);

// WiFiClient client;

// void setup() {
//   Serial.begin(115200);

//   lcd.init();
//   lcd.backlight();
//   lcd.print("Connecting WiFi");

//   WiFi.begin(ssid, password);

//   while (WiFi.status() != WL_CONNECTED) {
//     delay(500);
//   }

//   lcd.clear();
//   lcd.print("WiFi Connected");

//   sensors.begin();
//   delay(1500);
// }

// void loop() {

//   if (WiFi.status() == WL_CONNECTED) {

//     // 🔥 STEP 1: Read temp
//     sensors.requestTemperatures();
//     float temp = sensors.getTempCByIndex(0);

//     Serial.print("Temp: ");
//     Serial.println(temp);

//     // 🔥 STEP 2: Send to backend
//     HTTPClient http;
//     http.begin(client, predictURL);
//     http.addHeader("Content-Type", "application/json");

//     // 🚀 DEMO HACK: threshold high rakha for guaranteed trigger
//     String json = "{\"temp\":" + String(temp) + ",\"threshold\":28}";

//     int code = http.POST(json);

//     bool alert = false;
//     float predicted_temp = temp - 1.5;
//     int time_val = 12;

//     if (code > 0) {
//       String response = http.getString();
//       Serial.println(response);

//       if (response.indexOf("\"alert\":true") != -1) {
//         alert = true;
//       }
//     }

//     http.end();

//     // 🔥 STEP 3: Heater check
//     HTTPClient http2;
//     http2.begin(client, heaterURL);

//     int code2 = http2.GET();
//     bool heaterOn = false;

//     if (code2 > 0) {
//       String res = http2.getString();
//       if (res.indexOf("\"heater\":true") != -1) {
//         heaterOn = true;
//       }
//     }

//     http2.end();

//     // 🔥 STEP 4: FORCE DEMO LOGIC (IMPORTANT 💀)
//     if (temp < 28) {
//       alert = true;
//       predicted_temp = temp - 2;
//       time_val = 10;
//     }

//     // 🔥 STEP 5: LCD DISPLAY
//     lcd.clear();

//     lcd.setCursor(0,0);
//     lcd.print("T:");
//     lcd.print(temp,1);

//     lcd.setCursor(8,0);
//     lcd.print("P:");
//     lcd.print(predicted_temp,1);

//     lcd.setCursor(0,1);

//     if (heaterOn) {
//       lcd.print("HEATER ON");
//     }
//     else if (alert) {
//       lcd.print("Risk in ");
//       lcd.print(time_val);
//       lcd.print("s");
//     }
//     else {
//       lcd.print("System Safe");
//     }
//   }

//   delay(3000);
// }