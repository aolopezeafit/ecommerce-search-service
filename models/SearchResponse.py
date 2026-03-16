from pydantic import BaseModel
from datetime import datetime
from typing import Any, Dict, List, Optional, Union
from models.SearchFilters import SearchFilters
from models.ProductWithScore import ProductWithScore

class SearchResponse(BaseModel): 
    query: str
    total_resultados: int
    tiempo_busqueda_ms: int
    filtros_aplicados: SearchFilters
    resultados: List[ProductWithScore]