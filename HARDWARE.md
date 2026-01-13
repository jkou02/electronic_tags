# 📟 Especificaciones de Hardware

Guía detallada de componentes y conexiones para el sistema de etiquetas electrónicas.

## 🔌 Componentes Requeridos

### Por cada etiqueta electrónica

#### 1. ESP32-WROOM-32

**Especificaciones:**
- Microcontrolador: Xtensa dual-core 32-bit LX6
- Frecuencia: 240 MHz
- WiFi: 802.11 b/g/n (2.4 GHz)
- Bluetooth: v4.2 BR/EDR y BLE
- Flash: 4 MB
- SRAM: 520 KB
- GPIO: 34 pines
- Voltaje: 3.3V (tolerante a 5V en algunos pines)

**Dónde comprar:**
- AliExpress: ~$3-5 USD
- Amazon: ~$8-12 USD
- Tiendas locales de electrónica

**Alternativas compatibles:**
- ESP32 DevKit v1
- ESP32 NodeMCU
- ESP32-WROOM-32D
- ESP32-WROOM-32U (con antena externa)

#### 2. Display OLED SSD1306 128x64

**Especificaciones:**
- Resolución: 128x64 píxeles
- Tamaño: 0.96 pulgadas
- Interfaz: I2C (2 pines)
- Voltaje: 3.3V - 5V
- Color: Monocromático (blanco, azul o amarillo/azul)
- Controlador: SSD1306

**Características:**
- Bajo consumo de energía
- Alto contraste
- Ángulo de visión amplio (>160°)
- No requiere backlight

**Dónde comprar:**
- AliExpress: ~$2-4 USD
- Amazon: ~$5-8 USD
- Tiendas locales de electrónica

**Variantes:**
- 0.96" (recomendado para este proyecto)
- 1.3" (más grande, mismo código)

**IMPORTANTE**: Asegúrate de comprar la versión **I2C** (4 pines), no la versión SPI (7 pines).

#### 3. Cables y Accesorios

- **4x Cables Jumper** (Macho-Hembra o Macho-Macho según tu setup)
- **1x Cable USB** (Micro USB o USB-C según tu ESP32)
- **1x Fuente de alimentación** (5V, mínimo 500mA)

**Opcional:**
- Protoboard para pruebas
- Carcasa/case impreso en 3D
- Soporte para montaje en pared

## 🔧 Diagrama de Conexiones

### Conexión ESP32 ↔ OLED SSD1306

```
┌─────────────────────┐
│   ESP32-WROOM-32    │
│                     │
│  3.3V ●────────────●  VCC
│                     │
│   GND ●────────────●  GND
│                     │
│ GPIO21●────────────●  SDA
│  (SDA)              │
│                     │
│ GPIO22●────────────●  SCL
│  (SCL)              │
│                     │
└─────────────────────┘

     OLED SSD1306
    ┌──────────┐
    │ ▓▓▓▓▓▓▓▓ │
    │ ▓▓▓▓▓▓▓▓ │
    │ ▓▓▓▓▓▓▓▓ │
    └──────────┘
```

### Tabla de Conexiones

| ESP32 Pin | Nombre | OLED Pin | Descripción |
|-----------|--------|----------|-------------|
| 3.3V | Alimentación | VCC | Voltaje positivo (3.3V) |
| GND | Tierra | GND | Tierra común |
| GPIO 21 | SDA | SDA | Datos I2C (Serial Data) |
| GPIO 22 | SCL | SCL | Reloj I2C (Serial Clock) |

### Notas Importantes

1. **Voltaje**: Aunque el OLED puede funcionar con 5V, es recomendable usar 3.3V del ESP32 para evitar problemas.

2. **Resistencias Pull-up**: El bus I2C requiere resistencias pull-up, pero la mayoría de módulos OLED ya las incluyen. Si tu display no las tiene, agrega resistencias de 4.7kΩ entre SDA/SCL y VCC.

3. **Dirección I2C**: La mayoría de displays SSD1306 usan la dirección `0x3C`, pero algunos usan `0x3D`. Si el display no funciona, cambia en `config.h`:
   ```cpp
   #define SCREEN_ADDRESS 0x3D  // Cambiar de 0x3C a 0x3D
   ```

## 🔍 Verificación de Dirección I2C

Si no estás seguro de la dirección I2C de tu display, usa este sketch de Arduino:

```cpp
#include <Wire.h>

void setup() {
  Wire.begin(21, 22);  // SDA, SCL
  Serial.begin(115200);
  Serial.println("\nI2C Scanner");
}

void loop() {
  byte error, address;
  int nDevices = 0;
  
  Serial.println("Scanning...");
  
  for(address = 1; address < 127; address++) {
    Wire.beginTransmission(address);
    error = Wire.endTransmission();
    
    if (error == 0) {
      Serial.print("Device found at 0x");
      if (address < 16) Serial.print("0");
      Serial.println(address, HEX);
      nDevices++;
    }
  }
  
  if (nDevices == 0)
    Serial.println("No I2C devices found\n");
  else
    Serial.println("done\n");
  
  delay(5000);
}
```

## ⚡ Consumo de Energía

### Consumo Típico

| Componente | Consumo | Notas |
|------------|---------|-------|
| ESP32 (WiFi activo) | ~160-260 mA | Varía según transmisión |
| ESP32 (WiFi idle) | ~80-100 mA | Conectado pero sin transmitir |
| OLED SSD1306 | ~20-30 mA | Depende del contenido mostrado |
| **TOTAL** | **~200-300 mA** | Consumo promedio |

### Fuentes de Alimentación Recomendadas

1. **USB (5V, 500mA+)**: Ideal para desarrollo y pruebas
2. **Adaptador 5V 1A**: Para instalación permanente
3. **Power bank**: Para demos portátiles
4. **Batería LiPo 3.7V + regulador**: Para versión portable

## 🏗️ Montaje Físico

### Opción 1: Protoboard (Desarrollo)

Ideal para pruebas y desarrollo:
- Fácil de modificar
- No requiere soldadura
- Perfecto para MVP

### Opción 2: PCB Personalizado (Producción)

Para versión final:
- Diseñar PCB con KiCad o EasyEDA
- Incluir ESP32, display y regulador de voltaje
- Agregar conectores para programación

### Opción 3: Carcasa Impresa 3D

Diseño sugerido:
- Ventana para el display
- Espacio para ESP32 y cables
- Ranuras para ventilación
- Soporte para montaje en pared o estante

## 📐 Dimensiones

### ESP32-WROOM-32 DevKit
- Largo: ~55mm
- Ancho: ~28mm
- Alto: ~12mm (con pines)

### OLED SSD1306 0.96"
- Largo: ~27mm
- Ancho: ~27mm
- Alto: ~4mm
- Área visible: ~22x11mm

### Carcasa Sugerida
- Mínimo: 60x35x20mm
- Recomendado: 80x50x25mm (con espacio para cables)

## 🛡️ Protección y Durabilidad

### Recomendaciones

1. **Protección ESD**: Maneja los componentes con cuidado, evita estática
2. **Ventilación**: Asegura circulación de aire para el ESP32
3. **Aislamiento**: Usa carcasa para proteger de polvo y humedad
4. **Fijación**: Usa tornillos o adhesivo de doble cara para montar

### Entorno de Operación

- **Temperatura**: 0°C a 50°C (óptimo: 15-35°C)
- **Humedad**: 10% - 80% (sin condensación)
- **Altitud**: Hasta 2000m sobre nivel del mar

## 💰 Lista de Compras

### Kit Básico (1 etiqueta)

| Ítem | Cantidad | Precio Unit. | Total |
|------|----------|--------------|-------|
| ESP32-WROOM-32 | 1 | $5 | $5 |
| OLED SSD1306 0.96" I2C | 1 | $3 | $3 |
| Cables Jumper (pack) | 1 | $2 | $2 |
| Cable USB Micro | 1 | $2 | $2 |
| Fuente 5V 1A | 1 | $3 | $3 |
| **TOTAL** | | | **~$15** |

### Kit para 5 Etiquetas

| Ítem | Cantidad | Precio Unit. | Total |
|------|----------|--------------|-------|
| ESP32-WROOM-32 (pack 5) | 5 | $4 | $20 |
| OLED SSD1306 (pack 5) | 5 | $2.50 | $12.50 |
| Cables Jumper (pack) | 1 | $5 | $5 |
| Cables USB (pack 5) | 5 | $1.50 | $7.50 |
| Hub USB con fuente | 1 | $15 | $15 |
| **TOTAL** | | | **~$60** |

## 🔗 Enlaces Útiles

### Datasheets
- [ESP32-WROOM-32 Datasheet](https://www.espressif.com/sites/default/files/documentation/esp32-wroom-32_datasheet_en.pdf)
- [SSD1306 OLED Datasheet](https://cdn-shop.adafruit.com/datasheets/SSD1306.pdf)

### Tutoriales
- [ESP32 Pinout Reference](https://randomnerdtutorials.com/esp32-pinout-reference-gpios/)
- [I2C Communication](https://learn.sparkfun.com/tutorials/i2c)

### Tiendas Recomendadas
- **Internacional**: AliExpress, Banggood, Amazon
- **Chile**: Vistronica, Electronilab, MercadoLibre
- **Argentina**: ElectronicaEmbajadores, PatagoniaTec
- **México**: Steren, ElectronicaEstudio

## ⚠️ Advertencias de Seguridad

1. **No conectar/desconectar** componentes con el ESP32 encendido
2. **Verificar polaridad** antes de conectar alimentación
3. **No exceder 3.3V** en pines GPIO del ESP32
4. **Evitar cortocircuitos** entre pines
5. **Usar fuente adecuada** (5V regulada, mínimo 500mA)

---

**¿Dudas sobre hardware?** Consulta el README principal o la documentación del firmware.
