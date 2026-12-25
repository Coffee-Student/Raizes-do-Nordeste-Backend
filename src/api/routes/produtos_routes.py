"""Rota para consulta de cardápio por franquia (src/api/routes/produtos_routes.py)."""

from fastapi import APIRouter

from src.application.use_cases import ListarCardapioFranquiaUseCase
from src.infrastructure.repositories import CardapioFranquiaRepositoryMemory

cardapio_repo = CardapioFranquiaRepositoryMemory()

router = APIRouter(prefix="/franquias", tags=["Produtos / Cardápio"])


@router.get("/{franquia_id}/cardapio")
def listar_cardapio(franquia_id: int):
    """Endpoint para consulta do cardápio disponível de uma franquia."""
    use_case = ListarCardapioFranquiaUseCase(cardapio_repo)
    return use_case.executar(franquia_id)
