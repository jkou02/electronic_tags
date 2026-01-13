# 🏷️ Sistema de Etiquetas Electrónicas - MVP

Sistema completo de etiquetas electrónicas para mostrar información de productos (nombre y precio) que se actualiza en tiempo real mediante una API REST. Utiliza ESP32-WROOM-32 con display OLED 128x64 y comunicación WiFi.

![Estado](https://img.shields.io/badge/Estado-MVP-green)
![Python](https://img.shields.io/badge/Python-3.8+-blue)
![ESP32](https://img.shields.io/badge/ESP32-Arduino-orange)

## 📋 Descripción

Este proyecto implementa un sistema de etiquetas electrónicas similar a los usados en tiendas retail, pero en versión MVP para demostración. Permite:

- ✅ Gestionar productos desde una API REST
- ✅ Asignar productos a etiquetas de forma flexible
- ✅ Actualización automática de precios en tiempo real
- ✅ Panel web de administración intuitivo
- ✅ Múltiples etiquetas simultáneas

## 🏗️ Arquitectura

```
┌─────────────────┐
│   Panel Web     │ ◄── Gestión de productos y asignaciones
│  (HTML/CSS/JS)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   API REST      │ ◄── Backend FastAPI (Python)
│   (FastAPI)     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Base de Datos  │ ◄── Almacenamiento JSON
│     (JSON)      │
└─────────────────┘
         ▲
         │
    ┌────┴────┬────────┬────────┐
    │         │        │        │
┌───▼───┐ ┌──▼───┐ ┌──▼───┐ ┌──▼───┐
│ESP32  │ │ESP32 │ │ESP32 │ │ ...  │ ◄── Etiquetas electrónicas
│+OLED  │ │+OLED │ │+OLED │ │      │
└───────┘ └──────┘ └──────┘ └──────┘
```

## 📦 Componentes del Proyecto

### 1. Backend API (`/backend`)
- **Framework**: FastAPI (Python)
- **Base de datos**: JSON file
- **Funcionalidades**:
  - CRUD de productos
  - Gestión de asignaciones tag ↔ producto
  - Endpoint para ESP32

### 2. Firmware ESP32 (`/firmware`)
- **Plataforma**: Arduino IDE
- **Hardware**: ESP32-WROOM-32 + OLED SSD1306
- **Funcionalidades**:
  - Conexión WiFi con reconexión automática
  - Cliente HTTP para consultar API
  - Control de display OLED
  - Actualización cada 30 segundos

### 3. Panel Web (`/web`)
- **Tecnología**: HTML5, CSS3, JavaScript (vanilla)
- **Funcionalidades**:
  - Gestión de productos (crear, editar, eliminar)
  - Asignación de productos a etiquetas
  - Monitoreo de estado de etiquetas
  - Auto-actualización cada 5 segundos

## 🛠️ Hardware Requerido

Por cada etiqueta electrónica necesitas:

| Componente | Especificación | Cantidad | Precio Aprox. |
|------------|---------------|----------|---------------|
| ESP32-WROOM-32 | Microcontrolador con WiFi | 1 | $5-10 USD |
| Display OLED | SSD1306 128x64 I2C | 1 | $3-5 USD |
| Cables Jumper | Macho-Hembra | 4 | $1 USD |
| Cable USB | Micro USB o USB-C | 1 | $2 USD |
| Fuente 5V | USB o adaptador | 1 | $3 USD |

**Total por etiqueta**: ~$15-20 USD

### Conexiones Hardware

```
ESP32          OLED SSD1306
─────────────────────────
3.3V    ────►  VCC
GND     ────►  GND
GPIO 21 ────►  SDA (I2C Data)
GPIO 22 ────►  SCL (I2C Clock)
```

## 🚀 Instalación y Configuración

### Paso 1: Clonar el repositorio

```bash
cd ~/Documentos/Proyectos/electronic_tags
```

### Paso 2: Configurar Backend

```bash
cd backend

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac

# Instalar dependencias
pip install -r requirements.txt

# Iniciar servidor
uvicorn main:app --reload
```

El servidor estará en: http://localhost:8000

### Paso 3: Configurar Firmware ESP32

1. **Instalar Arduino IDE** (si no lo tienes)
2. **Agregar soporte ESP32**:
   - File → Preferences → Additional Board Manager URLs
   - Agregar: `https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json`
   - Tools → Board → Boards Manager → Buscar "ESP32" e instalar

3. **Instalar librerías** (Library Manager):
   - Adafruit GFX Library
   - Adafruit SSD1306
   - ArduinoJson (v6)

4. **Configurar WiFi y API**:
   - Abrir `firmware/electronic_tag/config.h`
   - Modificar:
     ```cpp
     #define WIFI_SSID "TU_RED_WIFI"
     #define WIFI_PASSWORD "TU_CONTRASEÑA"
     #define API_HOST "192.168.1.XXX"  // IP de tu PC
     #define TAG_ID "TAG001"  // ID único para esta etiqueta
     ```

5. **Cargar código**:
   - Abrir `firmware/electronic_tag/electronic_tag.ino`
   - Seleccionar placa: ESP32 Dev Module
   - Seleccionar puerto COM
   - Upload

### Paso 4: Abrir Panel Web

```bash
cd web
firefox index.html  # O tu navegador preferido
```

## 📖 Guía de Uso

### 1. Crear Productos

1. Abre el panel web
2. En la sección "Productos", completa el formulario:
   - Nombre del producto
   - Precio
   - Moneda
3. Haz clic en "Crear Producto"

### 2. Asignar Producto a Etiqueta

1. Enciende el ESP32 (aparecerá automáticamente en la sección "Etiquetas")
2. En la etiqueta deseada, selecciona un producto del menú desplegable
3. El cambio se aplica inmediatamente en la pantalla física

### 3. Actualizar Precio

1. Haz clic en "Editar" en el producto
2. Modifica el precio
3. Guarda los cambios
4. Todas las etiquetas con ese producto se actualizarán en máximo 30 segundos

## 🔍 API Endpoints

### Productos

```bash
# Crear producto
POST /api/products
Body: {"name": "Café Premium", "price": 2500, "currency": "CLP"}

# Listar productos
GET /api/products

# Actualizar producto
PUT /api/products/{product_id}
Body: {"name": "...", "price": ...}

# Eliminar producto
DELETE /api/products/{product_id}
```

### Etiquetas

```bash
# Listar etiquetas
GET /api/tags

# Asignar producto a etiqueta
POST /api/tags/{tag_id}/assign
Body: {"product_id": "prod_xxx"}

# Obtener datos para mostrar (usado por ESP32)
GET /api/tags/{tag_id}/display

# Desasignar producto
DELETE /api/tags/{tag_id}/assign
```

**Documentación completa**: http://localhost:8000/docs

## 🎯 Flujo de Trabajo

1. **Crear productos** en el panel web
2. **Encender etiquetas ESP32** (se registran automáticamente)
3. **Asignar productos** a etiquetas desde el panel
4. **Las etiquetas consultan** el API cada 30 segundos
5. **Actualizar precios** cuando sea necesario

## 📁 Estructura del Proyecto

```
electronic_tags/
├── backend/              # API REST (FastAPI)
│   ├── main.py          # Aplicación principal
│   ├── models.py        # Modelos Pydantic
│   ├── database.py      # Gestor de BD JSON
│   ├── config.py        # Configuración
│   ├── requirements.txt # Dependencias
│   └── README.md
├── firmware/            # Código ESP32 (Arduino)
│   ├── electronic_tag/
│   │   ├── electronic_tag.ino  # Sketch principal
│   │   ├── config.h            # Configuración
│   │   ├── display.h           # Header display
│   │   └── display.cpp         # Implementación display
│   └── README.md
├── web/                 # Panel de administración
│   ├── index.html       # Interfaz principal
│   ├── styles.css       # Estilos
│   ├── script.js        # Lógica JavaScript
│   └── README.md
└── README.md            # Este archivo
```

## 🐛 Solución de Problemas

### Backend no inicia
- Verifica que Python 3.8+ esté instalado
- Activa el entorno virtual
- Instala dependencias: `pip install -r requirements.txt`

### ESP32 no se conecta a WiFi
- Verifica SSID y contraseña en `config.h`
- Asegúrate de usar red 2.4GHz (ESP32 no soporta 5GHz)
- Revisa el Serial Monitor (115200 baud)

### Display no muestra nada
- Verifica conexiones físicas
- Prueba cambiar `SCREEN_ADDRESS` a `0x3D` en `config.h`
- Verifica que las librerías estén instaladas

### Etiqueta no actualiza
- Verifica que el backend esté corriendo
- Revisa la IP del API en `config.h`
- Asegúrate de que ESP32 y PC estén en la misma red
- Revisa el Serial Monitor para ver errores

## 🔮 Mejoras Futuras

- [ ] Soporte para imágenes en etiquetas (e-ink display)
- [ ] Autenticación y autorización
- [ ] Base de datos PostgreSQL/MySQL
- [ ] Historial de cambios de precios
- [ ] Notificaciones push a etiquetas
- [ ] Soporte para códigos de barras/QR
- [ ] Dashboard con estadísticas
- [ ] Modo offline para etiquetas

## 📄 Licencia

Este proyecto es un MVP para demostración. Úsalo libremente para aprender y desarrollar.

## 👨‍💻 Autor

Desarrollado como MVP para demostración de sistema de etiquetas electrónicas.

## 🙏 Agradecimientos

- FastAPI por el excelente framework
- Adafruit por las librerías de display
- Comunidad ESP32 por el soporte

---

**¿Preguntas o problemas?** Revisa los README individuales en cada carpeta (`backend/`, `firmware/`, `web/`) para más detalles.
