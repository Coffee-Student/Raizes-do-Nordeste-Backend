from fastapi import APIRouter
from pydantic import BaseModel

from src.application.use_cases import AtualizarEstoqueFranquiaUseCase
from src.infrastructure.repositories import EstoqueFranquiaRepositoryMemory

estoque_repo = EstoqueFranquiaRepositoryMemory()
router = APIRouter(prefix="/estoque", tags=["Estoque"])


class AtualizarEstoqueRequest(BaseModel):
    """Modelo de dados para atualização de estoque."""

    franquia_id: int
    produto_id: int
    quantidade: int


@router.post("/atualizar")
def atualizar_estoque(payload: AtualizarEstoqueRequest):
    """Endpoint para lançamento e atualização de estoque por franquia."""
    use_case = AtualizarEstoqueFranquiaUseCase(estoque_repo)
    estoque = use_case.executar(
        franquia_id=payload.franquia_id,
        produto_id=payload.produto_id,
        quantidade=payload.quantidade,
    )
    return {
        "mensagem": "Estoque atualizado",
        "quantidade": estoque.quantidade_atual,
    }
