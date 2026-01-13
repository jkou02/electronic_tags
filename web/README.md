# Panel Web de Administración

Interfaz web moderna para gestionar productos y asignar etiquetas electrónicas.

## 🌟 Características

- ✅ Crear, editar y eliminar productos
- ✅ Asignar productos a etiquetas en tiempo real
- ✅ Ver estado de conexión de etiquetas
- ✅ Actualización automática cada 5 segundos
- ✅ Interfaz responsive y moderna
- ✅ Sin dependencias externas (HTML/CSS/JS puro)

## 🚀 Uso

### Opción 1: Abrir directamente (recomendado para desarrollo)

Simplemente abre el archivo `index.html` en tu navegador:

```bash
# Desde la terminal
cd web
firefox index.html
# O chrome, chromium, etc.
```

### Opción 2: Servidor HTTP simple

Para evitar problemas de CORS, puedes usar un servidor HTTP local:

**Python 3:**
```bash
cd web
python -m http.server 8080
```

Luego abre: http://localhost:8080

**Node.js (si tienes npx):**
```bash
cd web
npx http-server -p 8080
```

## ⚙️ Configuración

1. **Asegúrate de que el backend esté corriendo** en `http://localhost:8000`

2. **Abre el panel web** en tu navegador

3. **Configura la URL del API** (si es diferente):
   - Por defecto: `http://localhost:8000`
   - Si el backend está en otra máquina: `http://IP:8000`
   - La URL se guarda automáticamente en localStorage

4. **Verifica la conexión** con el botón "Probar Conexión"

## 📋 Funcionalidades

### Gestión de Productos

- **Crear producto**: Completa el formulario con nombre, precio y moneda
- **Editar producto**: Haz clic en "Editar" en cualquier producto
- **Eliminar producto**: Haz clic en "Eliminar" (se desasignará de todas las etiquetas)

### Gestión de Etiquetas

- Las etiquetas aparecen automáticamente cuando se conectan por primera vez
- Usa el selector desplegable para asignar un producto
- Selecciona "-- Sin asignar --" para desasignar
- El cambio se aplica inmediatamente en la etiqueta física

### Indicadores de Estado

- **🟢 Verde**: Etiqueta con producto asignado
- **⚪ Gris**: Etiqueta sin producto asignado
- **Última conexión**: Muestra cuándo fue la última vez que la etiqueta consultó el API

## 🎨 Interfaz

El panel incluye:

- **Sección de Productos** (izquierda): Gestión completa de productos
- **Sección de Etiquetas** (derecha): Asignación de productos a etiquetas
- **Barra superior**: Configuración de URL del API y estado de conexión
- **Auto-actualización**: Los datos se refrescan cada 5 segundos automáticamente

## 🔧 Personalización

### Cambiar intervalo de actualización

En `script.js`, línea ~20:
```javascript
autoRefreshInterval = setInterval(() => {
    loadProducts();
    loadTags();
}, 5000);  // Cambiar a 10000 para 10 segundos
```

### Cambiar colores

En `styles.css`, modifica las variables CSS:
```css
:root {
    --primary-color: #2563eb;  /* Color principal */
    --success-color: #10b981;  /* Color de éxito */
    --danger-color: #ef4444;   /* Color de peligro */
    /* ... */
}
```

## 🐛 Solución de Problemas

### No se conecta al API

- Verifica que el backend esté corriendo: `http://localhost:8000/docs`
- Revisa la URL configurada en el panel
- Abre la consola del navegador (F12) para ver errores

### CORS Error

Si ves errores de CORS en la consola:
- Asegúrate de que el backend tenga CORS habilitado (ya está configurado)
- O usa un servidor HTTP local en lugar de abrir el archivo directamente

### No aparecen las etiquetas

- Las etiquetas solo aparecen después de conectarse por primera vez
- Verifica que el ESP32 esté conectado y consultando el API
- Revisa el Serial Monitor del ESP32 para ver si hay errores

## 📱 Responsive

El panel es completamente responsive y funciona en:
- 💻 Desktop
- 📱 Tablets
- 📱 Móviles

## 🔐 Seguridad

**IMPORTANTE**: Este panel está diseñado para uso en red local (desarrollo/MVP).

Para producción, considera:
- Agregar autenticación
- Usar HTTPS
- Validar permisos de usuario
- Implementar rate limiting
