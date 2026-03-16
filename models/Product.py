from pydantic import BaseModel
from datetime import datetime
from typing import Any, Dict, List, Optional, Union

class Product(BaseModel):
    """Modelo de producto."""
    id: str
    name: str
    description: str
    price: Union[str, float] 
    image_url: str
    category: str
    stock: int
    created_at: Union[str, datetime]
    updated_at: Union[str, datetime]
