# Backend API - Sistema de Etiquetas Electrónicas

API REST construida con FastAPI para gestionar productos y etiquetas electrónicas.

## 🚀 Instalación

```bash
# Crear entorno virtual (recomendado)
python -m venv venv
source venv/bin/activate  # En Linux/Mac
# venv\Scripts\activate  # En Windows

# Instalar dependencias
pip install -r requirements.txt
```

## ▶️ Ejecutar el servidor

```bash
# Modo desarrollo (con auto-reload)
uvicorn main:app --reload

# O usando Python directamente
python main.py
```

El servidor estará disponible en: `http://localhost:8000`

## 📚 Documentación

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔌 Endpoints

### Productos

- `POST /api/products` - Crear producto
- `GET /api/products` - Listar todos los productos
- `GET /api/products/{product_id}` - Obtener producto específico
- `PUT /api/products/{product_id}` - Actualizar producto
- `DELETE /api/products/{product_id}` - Eliminar producto

### Etiquetas

- `GET /api/tags` - Listar etiquetas y asignaciones
- `POST /api/tags/{tag_id}/assign` - Asignar producto a etiqueta
- `GET /api/tags/{tag_id}/display` - Obtener datos para mostrar (usado por ESP32)
- `DELETE /api/tags/{tag_id}/assign` - Desasignar producto

## 📝 Ejemplos de uso

### Crear un producto

```bash
curl -X POST http://localhost:8000/api/products \
  -H "Content-Type: application/json" \
  -d '{"name":"Café Premium","price":2500,"currency":"CLP"}'
```

### Asignar producto a etiqueta

```bash
curl -X POST http://localhost:8000/api/tags/TAG001/assign \
  -H "Content-Type: application/json" \
  -d '{"product_id":"prod_12345678"}'
```

### Obtener datos para mostrar (ESP32)

```bash
curl http://localhost:8000/api/tags/TAG001/display
```

## 💾 Base de datos

Los datos se almacenan en `database.json` con la siguiente estructura:

```json
{
  "products": {
    "prod_001": {
      "product_id": "prod_001",
      "name": "Café Premium",
      "price": 2500,
      "currency": "CLP"
    }
  },
  "assignments": {
    "TAG001": "prod_001"
  },
  "tags_last_seen": {
    "TAG001": "2026-01-13T14:00:00"
  }
}
```
