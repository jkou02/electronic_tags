"""
Configuración del servidor backend
"""

# Configuración del servidor
HOST = "0.0.0.0"
PORT = 8000

# Configuración CORS (permite acceso desde el panel web)
CORS_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:8000",
    "http://127.0.0.1:8000",
    "*"  # Para desarrollo - en producción especificar dominios exactos
]

# Archivo de base de datos
DATABASE_FILE = "database.json"

# Configuración de moneda por defecto
DEFAULT_CURRENCY = "CLP"
