/*
 * Implementación de funciones para controlar el display OLED
 */

#include "display.h"
#include "config.h"

// Crear objeto display
Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);

bool initDisplay() {
  // Inicializar I2C
  Wire.begin(I2C_SDA, I2C_SCL);
  
  // Inicializar display
  if(!display.begin(SSD1306_SWITCHCAPVCC, SCREEN_ADDRESS)) {
    Serial.println(F("Error: No se pudo inicializar el display SSD1306"));
    return false;
  }
  
  display.clearDisplay();
  display.setTextColor(SSD1306_WHITE);
  display.display();
  
  Serial.println(F("Display OLED inicializado correctamente"));
  return true;
}

void clearDisplay() {
  display.clearDisplay();
  display.display();
}

void showStartupScreen() {
  display.clearDisplay();
  display.setTextSize(2);
  display.setCursor(0, 10);
  display.println(F("ETIQUETA"));
  display.println(F("DIGITAL"));
  
  display.setTextSize(1);
  display.setCursor(0, 50);
  display.print(F("ID: "));
  display.println(TAG_ID);
  
  display.display();
}

void showWiFiConnecting() {
  display.clearDisplay();
  display.setTextSize(1);
  display.setCursor(0, 0);
  display.println(F("Conectando WiFi..."));
  display.println();
  display.println(WIFI_SSID);
  display.display();
}

void showWiFiConnected(String ip) {
  display.clearDisplay();
  display.setTextSize(1);
  display.setCursor(0, 0);
  display.println(F("WiFi Conectado!"));
  display.println();
  display.print(F("IP: "));
  display.println(ip);
  display.display();
}

void showWiFiError() {
  display.clearDisplay();
  display.setTextSize(1);
  display.setCursor(0, 0);
  display.println(F("ERROR WiFi"));
  display.println();
  display.println(F("Verificar config.h"));
  display.display();
}

void showProduct(String name, float price, String currency) {
  display.clearDisplay();
  
  // Mostrar nombre del producto (puede ocupar 2 líneas)
  display.setTextSize(1);
  display.setCursor(0, 0);
  
  // Dividir el nombre si es muy largo (máx 21 caracteres por línea en tamaño 1)
  if (name.length() > 21) {
    String line1 = name.substring(0, 21);
    String line2 = name.substring(21);
    
    // Buscar espacio para dividir mejor
    int lastSpace = line1.lastIndexOf(' ');
    if (lastSpace > 10) {
      line2 = line1.substring(lastSpace + 1) + line2;
      line1 = line1.substring(0, lastSpace);
    }
    
    display.println(line1);
    display.println(line2);
  } else {
    display.println(name);
  }
  
  // Línea separadora
  display.drawLine(0, 20, SCREEN_WIDTH, 20, SSD1306_WHITE);
  
  // Mostrar precio (grande)
  display.setTextSize(3);
  display.setCursor(0, 28);
  
  if (SHOW_CURRENCY) {
    display.print(CURRENCY_SYMBOL);
  }
  
  // Formatear precio con separador de miles
  if (price >= 1000) {
    int intPrice = (int)price;
    String priceStr = String(intPrice);
    String formatted = "";
    int len = priceStr.length();
    
    for (int i = 0; i < len; i++) {
      if (i > 0 && (len - i) % 3 == 0) {
        formatted += ".";
      }
      formatted += priceStr[i];
    }
    display.println(formatted);
  } else {
    display.println((int)price);
  }
  
  // Mostrar moneda (pequeño)
  display.setTextSize(1);
  display.setCursor(0, 56);
  display.print(currency);
  
  display.display();
}

void showError(String message) {
  display.clearDisplay();
  display.setTextSize(1);
  display.setCursor(0, 0);
  display.println(F("ERROR:"));
  display.println();
  display.println(message);
  display.display();
}

void showNoProduct() {
  display.clearDisplay();
  display.setTextSize(2);
  display.setCursor(0, 10);
  display.println(F("SIN"));
  display.println(F("PRODUCTO"));
  
  display.setTextSize(1);
  display.setCursor(0, 50);
  display.print(F("Tag: "));
  display.println(TAG_ID);
  
  display.display();
}

void showUpdating() {
  display.clearDisplay();
  display.setTextSize(1);
  display.setCursor(0, 28);
  display.println(F("  Actualizando..."));
  display.display();
}
