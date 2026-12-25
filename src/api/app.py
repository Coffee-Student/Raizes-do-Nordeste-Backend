from fastapi import FastAPI

from src.api.routes.auth_routes import router as auth_router
from src.api.routes.estoque_routes import router as estoque_router
from src.api.routes.pedidos_routes import router as pedidos_router
from src.api.routes.produtos_routes import router as produtos_router

# Instância principal do FastAPI
app = FastAPI(
    title="Raízes do Nordeste - API",
    description="Sistema de gestão de pedidos, estoque e franquias.",
    version="1.0.0",
)

# Registro de cada grupo de rotas da API
app.include_router(auth_router)
app.include_router(produtos_router)
app.include_router(estoque_router)
app.include_router(pedidos_router)


@app.get("/")
def home() -> dict:
    """Rota raiz para verificação de disponibilidade da API."""
    return {"status": "API Raízes do Nordeste rodando com sucesso!"}

