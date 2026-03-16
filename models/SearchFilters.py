from pydantic import BaseModel
from datetime import datetime
from typing import Any, Dict, List, Optional, Union

class SearchFilters(BaseModel):
    category: Optional[str] = None
    price_range: Optional[Dict[str, Optional[float]]] = None
    in_stock_only: bool = True