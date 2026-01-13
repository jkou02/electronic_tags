/*
 * Configuración de la Etiqueta Electrónica
 * 
 * IMPORTANTE: Modifica estos valores según tu configuración
 */

#ifndef CONFIG_H
#define CONFIG_H

// ==================== CONFIGURACIÓN WiFi ====================
#define WIFI_SSID "Nombre_WIFI"           // Cambia por el nombre de tu red WiFi
#define WIFI_PASSWORD "Clave_WIFI"     // Cambia por la contraseña de tu WiFi

// ==================== CONFIGURACIÓN API ====================
#define API_HOST "192.168.1.100"          // IP del servidor (cambia por la IP de tu PC)
#define API_PORT 8000                      // Puerto del servidor
#define TAG_ID "TAG003"                    // ID único de esta etiqueta (cambia para cada ESP32)

// URL completa del endpoint (se construye en runtime)
// No se puede usar String() en #define, se construye en el código principal

// ==================== CONFIGURACIÓN DISPLAY OLED ====================
#define SCREEN_WIDTH 128                   // Ancho del display OLED
#define SCREEN_HEIGHT 64                   // Alto del display OLED
#define OLED_RESET -1                      // Pin de reset (-1 si comparte reset con ESP32)
#define SCREEN_ADDRESS 0x3C                // Dirección I2C del display (0x3C o 0x3D)

// Pines I2C (ESP32 por defecto)
#define I2C_SDA 21                         // Pin SDA
#define I2C_SCL 22                         // Pin SCL

// ==================== CONFIGURACIÓN TIMING ====================
#define UPDATE_INTERVAL 30000              // Intervalo de actualización en ms (30 segundos)
#define WIFI_TIMEOUT 20000                 // Timeout para conexión WiFi (20 segundos)
#define HTTP_TIMEOUT 10000                 // Timeout para peticiones HTTP (10 segundos)

// ==================== CONFIGURACIÓN VISUAL ====================
#define CURRENCY_SYMBOL "$"                // Símbolo de moneda a mostrar
#define SHOW_CURRENCY true                 // Mostrar símbolo de moneda

#endif
