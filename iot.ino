#include <rpcWiFi.h>
#include <WiFiClient.h>
#include <WebServer.h>
#include "Free_Fonts.h" // Include the header file attached to this sketch
#include "SPI.h"
#include "TFT_eSPI.h"
#include "ssid.h"

// Use hardware SPI
TFT_eSPI tft = TFT_eSPI();

WebServer server(80);

int getLight() {
  int light = analogRead(WIO_LIGHT);
  Serial.print("Light value: ");
  Serial.println(light);
  return light;
}

void showIp() {
  tft.fillScreen(TFT_BLUE);
  tft.print(WiFi.localIP()); 
}

void setup(void) {
  Serial.begin(9600);

  pinMode(WIO_LIGHT, INPUT);
  pinMode(WIO_KEY_A, INPUT_PULLUP);
  tft.begin();
  tft.setRotation(1);    
  tft.setTextColor(TFT_YELLOW);
  tft.setFreeFont(FSB24);
  tft.println();

  WiFi.mode(WIFI_STA);
  WiFi.begin(ssid, password);
  Serial.println("");

  // Wait for connection
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("");
  Serial.print("Connected to ");
  Serial.println(ssid);
  Serial.print("IP address: ");
  Serial.println(WiFi.localIP());
  showIp();

  server.on("/", []() {
    server.send(200, "application/json", "{\"get\":[{\"route\":\"light\",\"text\":\"Light level\"},{\"route\":\"color\",\"text\":\"Current color\"}],\"set\":[{\"route\":\"color\",\"dataType\":\"uint32\",\"text\":\"Set color\"}]}");
  });

  server.on("/get/light", []() {
    String lightLevel = String(getLight());
    server.send(200, "application/json", "{\"lightLevel\":\"" + lightLevel + "\"}");
  });

  String colorString = "123456"; // hex barva FF00FF
  uint32_t color = strtoul(colorString.c_str(), NULL, 16);

  server.on("/set/color/{}", [&]() {
    String colorString = server.pathArg(0);
    color = strtoul(colorString.c_str(), NULL, 16);
    tft.fillScreen(color);
    server.send(200, "application/json", "{\"colorSet\":\"" + colorString + "\"}");
  });

  server.on("/get/color", [&]() {
    server.send(200, "application/json", "{\"currentColor\":\"" + String(color, HEX) + "\"}");
  });

  server.begin();
  Serial.println("HTTP server started");
}

void loop(void) {
  server.handleClient();
  if (digitalRead(WIO_KEY_A) == LOW) {
    showIp();
    Serial.println("IP showned");
    delay(1000);
   }
}
