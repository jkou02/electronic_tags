/*
 * Funciones para controlar el display OLED
 */

#ifndef DISPLAY_H
#define DISPLAY_H

#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>

// Inicializar el display
bool initDisplay();

// Mostrar pantalla de inicio
void showStartupScreen();

// Mostrar estado de conexión WiFi
void showWiFiConnecting();
void showWiFiConnected(String ip);
void showWiFiError();

// Mostrar información del producto
void showProduct(String name, float price, String currency);

// Mostrar mensaje de error
void showError(String message);

// Mostrar "Sin producto asignado"
void showNoProduct();

// Mostrar estado de actualización
void showUpdating();

// Limpiar pantalla
void clearDisplay();

#endif
