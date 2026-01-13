"""
API REST para sistema de etiquetas electrónicas
"""
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from datetime import datetime
from typing import List
import uuid

import config
from models import (
    Product, ProductCreate, ProductUpdate, 
    TagAssignment, TagInfo, DisplayResponse
)
from database import db

# Crear aplicación FastAPI
app = FastAPI(
    title="Electronic Tags API",
    description="API para gestionar etiquetas electrónicas y productos",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=config.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==================== ENDPOINTS DE PRODUCTOS ====================

@app.post("/api/products", response_model=Product, status_code=status.HTTP_201_CREATED)
async def create_product(product_data: ProductCreate):
    """Crear un nuevo producto"""
    # Generar ID único para el producto
    product_id = f"prod_{uuid.uuid4().hex[:8]}"
    
    product = Product(
        product_id=product_id,
        name=product_data.name,
        price=product_data.price,
        currency=product_data.currency
    )
    
    created_product = db.create_product(product)
    return created_product


@app.get("/api/products", response_model=List[Product])
async def get_all_products():
    """Obtener todos los productos"""
    products = db.get_all_products()
    return products


@app.get("/api/products/{product_id}", response_model=Product)
async def get_product(product_id: str):
    """Obtener un producto específico"""
    product = db.get_product(product_id)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Producto {product_id} no encontrado"
        )
    return product


@app.put("/api/products/{product_id}", response_model=Product)
async def update_product(product_id: str, product_update: ProductUpdate):
    """Actualizar un producto"""
    # Verificar que el producto existe
    existing_product = db.get_product(product_id)
    if not existing_product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Producto {product_id} no encontrado"
        )
    
    # Actualizar solo los campos proporcionados
    updates = product_update.model_dump(exclude_unset=True)
    updated_product = db.update_product(product_id, updates)
    
    return updated_product


@app.delete("/api/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(product_id: str):
    """Eliminar un producto"""
    success = db.delete_product(product_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Producto {product_id} no encontrado"
        )
    return None


# ==================== ENDPOINTS DE ETIQUETAS ====================

@app.get("/api/tags", response_model=List[TagInfo])
async def get_all_tags():
    """Obtener todas las etiquetas y sus asignaciones"""
    all_tags = db.get_all_tags()
    assignments = db.get_all_assignments()
    
    tags_info = []
    for tag_id in all_tags:
        product_id = assignments.get(tag_id)
        product_name = None
        
        if product_id:
            product = db.get_product(product_id)
            if product:
                product_name = product.name
        
        last_seen_str = db.get_tag_last_seen(tag_id)
        last_seen = datetime.fromisoformat(last_seen_str) if last_seen_str else None
        
        tags_info.append(TagInfo(
            tag_id=tag_id,
            product_id=product_id,
            product_name=product_name,
            last_seen=last_seen
        ))
    
    return tags_info


@app.post("/api/tags/{tag_id}/assign", status_code=status.HTTP_200_OK)
async def assign_product_to_tag(tag_id: str, assignment: TagAssignment):
    """Asignar un producto a una etiqueta"""
    success = db.assign_product_to_tag(tag_id, assignment.product_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Producto {assignment.product_id} no encontrado"
        )
    
    return {
        "message": f"Producto {assignment.product_id} asignado a etiqueta {tag_id}",
        "tag_id": tag_id,
        "product_id": assignment.product_id
    }


@app.delete("/api/tags/{tag_id}/assign", status_code=status.HTTP_204_NO_CONTENT)
async def unassign_tag(tag_id: str):
    """Desasignar el producto de una etiqueta"""
    success = db.unassign_tag(tag_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Etiqueta {tag_id} no tiene producto asignado"
        )
    return None


@app.get("/api/tags/{tag_id}/display", response_model=DisplayResponse)
async def get_tag_display(tag_id: str):
    """
    Endpoint usado por ESP32 para obtener qué mostrar en la pantalla
    """
    # Actualizar última vez vista
    db.update_tag_last_seen(tag_id)
    
    # Obtener asignación
    product_id = db.get_tag_assignment(tag_id)
    
    if not product_id:
        # No hay producto asignado
        return DisplayResponse(
            tag_id=tag_id,
            product=None,
            message="No product assigned",
            last_updated=datetime.now()
        )
    
    # Obtener datos del producto
    product = db.get_product(product_id)
    
    if not product:
        # El producto fue eliminado pero la asignación sigue
        db.unassign_tag(tag_id)
        return DisplayResponse(
            tag_id=tag_id,
            product=None,
            message="Assigned product not found",
            last_updated=datetime.now()
        )
    
    # Retornar datos del producto
    return DisplayResponse(
        tag_id=tag_id,
        product={
            "name": product.name,
            "price": product.price,
            "currency": product.currency
        },
        last_updated=datetime.now()
    )


# ==================== ENDPOINT RAÍZ ====================

@app.get("/")
async def root():
    """Endpoint raíz con información de la API"""
    return {
        "message": "Electronic Tags API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "products": "/api/products",
            "tags": "/api/tags"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=config.HOST, port=config.PORT)
