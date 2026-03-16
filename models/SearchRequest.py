from pydantic import BaseModel, Field
from typing import Optional

class SearchRequest(BaseModel): 
    search: str = Field(..., description="Texto de búsqueda")
    page: int = Field(5, ge=1, le=50, description="Página de resultados")
    limit: int = Field(5, ge=1, le=50, description="Resultados por página")
    category: Optional[str] = Field(None, description="Filtro por categoría")
    price_min: Optional[float] = Field(None, ge=0, description="Precio mínimo")
    price_max: Optional[float] = Field(None, gt=0, description="Precio máximo") 
    include_out_of_stock: bool = Field(False, description="Incluir productos sin stock")