"""Endpoints del API REST."""
from fastapi import APIRouter, HTTPException, BackgroundTasks
from fastapi.responses import JSONResponse 
import os
import httpx
from models.SearchRequest import SearchRequest
from models.SearchResponse import SearchResponse

router = APIRouter()
 

@router.post("/search", response_model=SearchResponse)
async def search(search_request: SearchRequest):
    try:
        SEARCH_SERVICE_URL = os.getenv(
            "ECOMMERCESEARCHAIGATEWAYSERVICE_URL",
            "http://localhost:29201/api/v1/predict"
        )
        payload = {
            "search": search_request.search,
            "page": search_request.page,
            "limit": search_request.limit
        } 
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.post(
                SEARCH_SERVICE_URL,
                json=payload
            )
            response.raise_for_status()
        json=response.json()
        return SearchResponse(**json)

    except httpx.RequestError as e:
        raise HTTPException(
            status_code=500,
            detail=f"Search AI gateway unavailable: {str(e)}"
        )
    except httpx.HTTPStatusError as e:
        raise HTTPException(
            status_code=e.response.status_code,
            detail=e.response.text
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )