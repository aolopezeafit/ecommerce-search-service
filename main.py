from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware  
from api.routes import router 

app = FastAPI(title="Product Search API")

# Configurar CORS - Permitir TODO desde cualquier lugar
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite cualquier origen
    allow_credentials=True,  # Permite cookies y credenciales
    allow_methods=["*"],  # Permite todos los métodos HTTP
    allow_headers=["*"],  # Permite cualquier header
    expose_headers=["*"],  # Expone todos los headers en respuestas
)
 
app.include_router(router, prefix="/api/v1")
 

@app.get("/")
async def root():
    """Endpoint raíz con información básica."""
    return {
        "message": "ECOMMERCE-SEARCH-SERVICE",
        "version": "1.0.0" 
    }

@app.get("/ping")
async def ping():
    """Endpoint simple para verificar que la API está funcionando."""
    return {"status": "ok", "timestamp": "2025-01-01T00:00:00Z"}