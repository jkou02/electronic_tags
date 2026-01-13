"""
Modelos Pydantic para validación de datos
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class Product(BaseModel):
    """Modelo de producto"""
    product_id: str = Field(..., description="ID único del producto")
    name: str = Field(..., min_length=1, max_length=100, description="Nombre del producto")
    price: float = Field(..., gt=0, description="Precio del producto")
    currency: str = Field(default="CLP", description="Moneda del precio")
    
    class Config:
        json_schema_extra = {
            "example": {
                "product_id": "prod_001",
                "name": "Café Premium",
                "price": 2500,
                "currency": "CLP"
            }
        }


class ProductCreate(BaseModel):
    """Modelo para crear un producto (sin ID, se genera automáticamente)"""
    name: str = Field(..., min_length=1, max_length=100)
    price: float = Field(..., gt=0)
    currency: str = Field(default="CLP")


class ProductUpdate(BaseModel):
    """Modelo para actualizar un producto"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    price: Optional[float] = Field(None, gt=0)
    currency: Optional[str] = None


class TagAssignment(BaseModel):
    """Modelo para asignar un producto a una etiqueta"""
    product_id: str = Field(..., description="ID del producto a asignar")
    
    class Config:
        json_schema_extra = {
            "example": {
                "product_id": "prod_001"
            }
        }


class TagInfo(BaseModel):
    """Información de una etiqueta y su asignación"""
    tag_id: str
    product_id: Optional[str] = None
    product_name: Optional[str] = None
    last_seen: Optional[datetime] = None


class DisplayResponse(BaseModel):
    """Respuesta para el ESP32 con datos a mostrar"""
    tag_id: str
    product: Optional[dict] = None
    message: Optional[str] = None
    last_updated: datetime
    
    class Config:
        json_schema_extra = {
            "example": {
                "tag_id": "TAG001",
                "product": {
                    "name": "Café Premium",
                    "price": 2500,
                    "currency": "CLP"
                },
                "last_updated": "2026-01-13T14:00:00"
            }
        }
