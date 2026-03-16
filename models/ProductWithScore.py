from pydantic import BaseModel, Field
from datetime import datetime
from typing import Any, Dict, List, Optional, Union
from models.Product import Product

class ProductWithScore(Product):
    """Producto con score de relevancia para resultados de búsqueda."""
    score_semantico: float = Field(..., description="Score de similaridad semántica")
    relevancia: str = Field(..., description="Nivel de relevancia: alta, media, baja")