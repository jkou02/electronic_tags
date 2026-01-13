/*
 * Sistema de Etiqueta Electrónica
 * 
 * Muestra información de productos en un display OLED 128x64
 * Se actualiza mediante API REST vía WiFi
 * 
 * Hardware:
 * - ESP32-WROOM-32
 * - Display OLED SSD1306 128x64 (I2C)
 * 
 * Librerías requeridas:
 * - Adafruit GFX Library
 * - Adafruit SSD1306
 * - ArduinoJson (v6)
 */

#include <WiFi.h>
#include <HTTPClient.h>
#include <ArduinoJson.h>
#include <Wire.h>
#include "config.h"
#include "display.h"

// Variables globales
unsigned long lastUpdate = 0;
bool wifiConnected = false;
String currentProductName = "";
float currentProductPrice = 0;
String currentProductCurrency = "";
String apiUrl = "";  // URL del API (se construye en setup)

void setup() {
  // Construir URL del API
  apiUrl = String("http://") + API_HOST + ":" + String(API_PORT) + "/api/tags/" + TAG_ID + "/display";
  
  // Inicializar Serial
  Serial.begin(115200);
  delay(1000);
  
  Serial.println(F("\n\n================================="));
  Serial.println(F("  ETIQUETA ELECTRÓNICA v1.0"));
  Serial.println(F("================================="));
  Serial.print(F("Tag ID: "));
  Serial.println(TAG_ID);
  Serial.println();
  
  // Inicializar display
  if (!initDisplay()) {
    Serial.println(F("FATAL: No se pudo inicializar el display"));
    while(1) { delay(1000); }  // Detener ejecución
  }
  
  // Mostrar pantalla de inicio
  showStartupScreen();
  delay(2000);
  
  // Conectar a WiFi
  connectWiFi();
  
  // Primera actualización
  if (wifiConnected) {
    updateProductData();
  }
}

void loop() {
  // Verificar conexión WiFi
  if (WiFi.status() != WL_CONNECTED) {
    if (wifiConnected) {
      Serial.println(F("WiFi desconectado. Intentando reconectar..."));
      wifiConnected = false;
      showWiFiConnecting();
    }
    connectWiFi();
  }
  
  // Actualizar datos del producto cada UPDATE_INTERVAL
  if (wifiConnected && (millis() - lastUpdate >= UPDATE_INTERVAL)) {
    updateProductData();
  }
  
  delay(1000);  // Pequeña pausa para no saturar el loop
}

void connectWiFi() {
  showWiFiConnecting();
  Serial.print(F("Conectando a WiFi: "));
  Serial.println(WIFI_SSID);
  
  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  
  unsigned long startAttempt = millis();
  
  while (WiFi.status() != WL_CONNECTED && 
         millis() - startAttempt < WIFI_TIMEOUT) {
    delay(500);
    Serial.print(".");
  }
  
  Serial.println();
  
  if (WiFi.status() == WL_CONNECTED) {
    wifiConnected = true;
    String ip = WiFi.localIP().toString();
    
    Serial.println(F("WiFi conectado!"));
    Serial.print(F("Dirección IP: "));
    Serial.println(ip);
    Serial.print(F("API URL: "));
    Serial.println(apiUrl);
    Serial.println();
    
    showWiFiConnected(ip);
    delay(2000);
  } else {
    wifiConnected = false;
    Serial.println(F("ERROR: No se pudo conectar a WiFi"));
    Serial.println(F("Verifica SSID y contraseña en config.h"));
    showWiFiError();
    delay(5000);
  }
}

void updateProductData() {
  if (!wifiConnected) {
    return;
  }
  
  showUpdating();
  Serial.println(F("Consultando API..."));
  
  HTTPClient http;
  http.begin(apiUrl);
  http.setTimeout(HTTP_TIMEOUT);
  
  int httpCode = http.GET();
  
  if (httpCode == HTTP_CODE_OK) {
    String payload = http.getString();
    Serial.println(F("Respuesta recibida:"));
    Serial.println(payload);
    
    // Parsear JSON
    JsonDocument doc;
    DeserializationError error = deserializeJson(doc, payload);
    
    if (error) {
      Serial.print(F("Error parseando JSON: "));
      Serial.println(error.c_str());
      showError("Error JSON");
      http.end();
      return;
    }
    
    // Verificar si hay producto asignado
    if (doc["product"].isNull()) {
      Serial.println(F("No hay producto asignado a esta etiqueta"));
      showNoProduct();
      currentProductName = "";
      currentProductPrice = 0;
      currentProductCurrency = "";
    } else {
      // Extraer datos del producto
      String name = doc["product"]["name"].as<String>();
      float price = doc["product"]["price"].as<float>();
      String currency = doc["product"]["currency"].as<String>();
      
      Serial.println(F("Producto recibido:"));
      Serial.print(F("  Nombre: "));
      Serial.println(name);
      Serial.print(F("  Precio: "));
      Serial.print(price);
      Serial.print(F(" "));
      Serial.println(currency);
      
      // Actualizar display
      showProduct(name, price, currency);
      
      // Guardar datos actuales
      currentProductName = name;
      currentProductPrice = price;
      currentProductCurrency = currency;
    }
    
    lastUpdate = millis();
    Serial.println(F("Actualización completada\n"));
    
  } else if (httpCode == HTTP_CODE_NOT_FOUND) {
    Serial.println(F("ERROR 404: Endpoint no encontrado"));
    Serial.println(F("Verifica la URL del API en config.h"));
    showError("API no encontrada");
    
  } else if (httpCode < 0) {
    Serial.print(F("Error de conexión HTTP: "));
    Serial.println(http.errorToString(httpCode));
    showError("Error conexion");
    
  } else {
    Serial.print(F("Error HTTP: "));
    Serial.println(httpCode);
    showError("Error HTTP " + String(httpCode));
  }
  
  http.end();
}
