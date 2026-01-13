"""
Gestor de base de datos JSON simple
"""
import json
import os
from typing import Dict, List, Optional
from datetime import datetime
from models import Product
import config


class Database:
    """Clase para manejar la base de datos JSON"""
    
    def __init__(self, db_file: str = None):
        self.db_file = db_file or config.DATABASE_FILE
        self._ensure_db_exists()
    
    def _ensure_db_exists(self):
        """Crea el archivo de base de datos si no existe"""
        if not os.path.exists(self.db_file):
            initial_data = {
                "products": {},
                "assignments": {},
                "tags_last_seen": {}
            }
            self._write_data(initial_data)
    
    def _read_data(self) -> dict:
        """Lee los datos del archivo JSON"""
        try:
            with open(self.db_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error leyendo base de datos: {e}")
            return {"products": {}, "assignments": {}, "tags_last_seen": {}}
    
    def _write_data(self, data: dict):
        """Escribe los datos al archivo JSON"""
        try:
            with open(self.db_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error escribiendo base de datos: {e}")
    
    # ==================== PRODUCTOS ====================
    
    def create_product(self, product: Product) -> Product:
        """Crea un nuevo producto"""
        data = self._read_data()
        data["products"][product.product_id] = product.model_dump()
        self._write_data(data)
        return product
    
    def get_product(self, product_id: str) -> Optional[Product]:
        """Obtiene un producto por ID"""
        data = self._read_data()
        product_data = data["products"].get(product_id)
        if product_data:
            return Product(**product_data)
        return None
    
    def get_all_products(self) -> List[Product]:
        """Obtiene todos los productos"""
        data = self._read_data()
        return [Product(**p) for p in data["products"].values()]
    
    def update_product(self, product_id: str, updates: dict) -> Optional[Product]:
        """Actualiza un producto"""
        data = self._read_data()
        if product_id not in data["products"]:
            return None
        
        # Actualizar solo los campos proporcionados
        for key, value in updates.items():
            if value is not None:
                data["products"][product_id][key] = value
        
        self._write_data(data)
        return Product(**data["products"][product_id])
    
    def delete_product(self, product_id: str) -> bool:
        """Elimina un producto"""
        data = self._read_data()
        if product_id in data["products"]:
            del data["products"][product_id]
            
            # También eliminar asignaciones de este producto
            tags_to_unassign = [
                tag_id for tag_id, pid in data["assignments"].items() 
                if pid == product_id
            ]
            for tag_id in tags_to_unassign:
                del data["assignments"][tag_id]
            
            self._write_data(data)
            return True
        return False
    
    # ==================== ASIGNACIONES ====================
    
    def assign_product_to_tag(self, tag_id: str, product_id: str) -> bool:
        """Asigna un producto a una etiqueta"""
        data = self._read_data()
        
        # Verificar que el producto existe
        if product_id not in data["products"]:
            return False
        
        data["assignments"][tag_id] = product_id
        self._write_data(data)
        return True
    
    def unassign_tag(self, tag_id: str) -> bool:
        """Desasigna el producto de una etiqueta"""
        data = self._read_data()
        if tag_id in data["assignments"]:
            del data["assignments"][tag_id]
            self._write_data(data)
            return True
        return False
    
    def get_tag_assignment(self, tag_id: str) -> Optional[str]:
        """Obtiene el product_id asignado a una etiqueta"""
        data = self._read_data()
        return data["assignments"].get(tag_id)
    
    def get_all_assignments(self) -> Dict[str, str]:
        """Obtiene todas las asignaciones tag_id -> product_id"""
        data = self._read_data()
        return data["assignments"]
    
    def update_tag_last_seen(self, tag_id: str):
        """Actualiza la última vez que se vio una etiqueta"""
        data = self._read_data()
        data["tags_last_seen"][tag_id] = datetime.now().isoformat()
        self._write_data(data)
    
    def get_tag_last_seen(self, tag_id: str) -> Optional[str]:
        """Obtiene la última vez que se vio una etiqueta"""
        data = self._read_data()
        return data["tags_last_seen"].get(tag_id)
    
    def get_all_tags(self) -> List[str]:
        """Obtiene todas las etiquetas conocidas (que han hecho alguna petición)"""
        data = self._read_data()
        # Combinar tags de assignments y last_seen
        all_tags = set(data["assignments"].keys()) | set(data["tags_last_seen"].keys())
        return sorted(list(all_tags))


# Instancia global de la base de datos
db = Database()
