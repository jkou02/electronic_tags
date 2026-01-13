# Firmware ESP32 - Etiqueta Electrónica

Código Arduino para ESP32 que controla una etiqueta electrónica con display OLED.

## 📦 Hardware Requerido

- **ESP32-WROOM-32** (o compatible)
- **Display OLED SSD1306 128x64** (interfaz I2C)
- **Cables jumper** (4 unidades)
- **Cable USB** para programar el ESP32

## 🔌 Conexiones

Conecta el display OLED al ESP32 según esta tabla:

| ESP32 Pin | OLED Pin | Descripción |
|-----------|----------|-------------|
| 3.3V      | VCC      | Alimentación |
| GND       | GND      | Tierra |
| GPIO 21   | SDA      | Datos I2C |
| GPIO 22   | SCL      | Clock I2C |

## 📚 Librerías Requeridas

Instala estas librerías desde el **Library Manager** de Arduino IDE:

1. **Adafruit GFX Library** (by Adafruit)
2. **Adafruit SSD1306** (by Adafruit)
3. **ArduinoJson** (by Benoit Blanchon) - **Versión 6.x**

### Cómo instalar librerías:

1. Abre Arduino IDE
2. Ve a `Sketch` → `Include Library` → `Manage Libraries...`
3. Busca cada librería por nombre
4. Haz clic en `Install`

## ⚙️ Configuración

Antes de cargar el código, **DEBES** editar el archivo `config.h`:

```cpp
// WiFi
#define WIFI_SSID "TU_RED_WIFI"           // Nombre de tu red WiFi
#define WIFI_PASSWORD "TU_CONTRASEÑA"     // Contraseña WiFi

// API
#define API_HOST "192.168.1.100"          // IP de tu PC donde corre el servidor
#define TAG_ID "TAG001"                    // ID único de esta etiqueta
```

### Cómo obtener la IP de tu PC:

**Linux:**
```bash
ip addr show | grep inet
# O más simple:
hostname -I
```

**Windows:**
```cmd
ipconfig
```

**Mac:**
```bash
ifconfig | grep inet
```

## 🚀 Cargar el Código

1. Abre `electronic_tag.ino` en Arduino IDE
2. Selecciona la placa: `Tools` → `Board` → `ESP32 Arduino` → `ESP32 Dev Module`
3. Selecciona el puerto: `Tools` → `Port` → (tu puerto COM/ttyUSB)
4. Haz clic en el botón `Upload` (→)

## 🔍 Monitor Serial

Para ver los mensajes de debug:

1. Abre el Serial Monitor: `Tools` → `Serial Monitor`
2. Configura la velocidad a **115200 baud**

Verás mensajes como:
```
=================================
  ETIQUETA ELECTRÓNICA v1.0
=================================
Tag ID: TAG001

Conectando a WiFi: MiRed
WiFi conectado!
Dirección IP: 192.168.1.150
API URL: http://192.168.1.100:8000/api/tags/TAG001/display

Consultando API...
Respuesta recibida:
{"tag_id":"TAG001","product":{"name":"Café Premium","price":2500,"currency":"CLP"},...}
Producto recibido:
  Nombre: Café Premium
  Precio: 2500 CLP
Actualización completada
```

## 🎯 Funcionamiento

1. Al iniciar, el ESP32 se conecta a WiFi
2. Consulta el endpoint `/api/tags/{TAG_ID}/display`
3. Si hay un producto asignado, lo muestra en el display
4. Se actualiza automáticamente cada 30 segundos

## 🐛 Solución de Problemas

### No se conecta a WiFi
- Verifica SSID y contraseña en `config.h`
- Asegúrate de que el ESP32 esté en rango de la red
- Verifica que la red sea 2.4GHz (ESP32 no soporta 5GHz)

### Error "Display not found"
- Verifica las conexiones físicas
- Prueba cambiar `SCREEN_ADDRESS` a `0x3D` en `config.h`
- Algunos displays usan dirección 0x3D en lugar de 0x3C

### Error HTTP 404
- Verifica que el servidor backend esté corriendo
- Verifica la IP del servidor en `config.h`
- Asegúrate de que el ESP32 y el servidor estén en la misma red

### No muestra el producto
- Verifica que hayas asignado un producto a esta etiqueta desde la API
- Revisa el Serial Monitor para ver los mensajes de error
- Prueba el endpoint manualmente: `curl http://IP:8000/api/tags/TAG001/display`

## 🔧 Personalización

### Cambiar intervalo de actualización

En `config.h`:
```cpp
#define UPDATE_INTERVAL 30000  // Cambiar a 60000 para 1 minuto
```

### Cambiar símbolo de moneda

En `config.h`:
```cpp
#define CURRENCY_SYMBOL "$"    // Cambiar a "€", "£", etc.
```

### Múltiples etiquetas

Para crear múltiples etiquetas:
1. Copia la carpeta `electronic_tag` con otro nombre (ej: `electronic_tag_2`)
2. Cambia el `TAG_ID` en `config.h` (ej: `TAG002`, `TAG003`)
3. Carga el código en cada ESP32
