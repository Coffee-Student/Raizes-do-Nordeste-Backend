from typing import List

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel

from src.application.use_cases import (
    AtualizarStatusPedidoUseCase,
    CriarPedidoUseCase,
)
from src.domain.entities import ItemPedido, StatusPedido
from src.infrastructure.repositories import (
    EstoqueFranquiaRepositoryMemory,
    PedidoRepositoryMemory,
)

pedido_repo = PedidoRepositoryMemory()
estoque_repo = EstoqueFranquiaRepositoryMemory()

router = APIRouter(prefix="/pedidos", tags=["Pedidos"])


class ItemPedidoRequest(BaseModel):
    """Modelo de dados para item de pedido na requisição."""

    produto_id: int
    quantidade: int
    preco_unitario: float


class CriarPedidoRequest(BaseModel):
    """Modelo de dados para criação de um novo pedido."""

    cliente_id: int
    franquia_id: int
    itens: List[ItemPedidoRequest]


class AtualizarStatusPedidoRequest(BaseModel):
    """Modelo de dados para atualização do status do pedido."""

    novo_status: StatusPedido


@router.post("", status_code=status.HTTP_201_CREATED)
def criar_pedido(payload: CriarPedidoRequest):
    """Endpoint para registro de novo pedido com baixa de estoque."""
    try:
        use_case = CriarPedidoUseCase(pedido_repo, estoque_repo)

        # Converte a lista de DTOs da requisição para Entidades de Domínio
        itens_entidade = [
            ItemPedido(
                produto_id=item.produto_id,
                quantidade=item.quantidade,
                preco_unitario=item.preco_unitario,
            )
            for item in payload.itens
        ]

        pedido = use_case.executar(
            cliente_id=payload.cliente_id,
            franquia_id=payload.franquia_id,
            itens=itens_entidade,
        )
        return {
            "pedido_id": pedido.id,
            "status": pedido.status,
            "mensagem": "Pedido criado com sucesso",
        }
    except ValueError as err:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=str(err)
        )


@router.patch("/{pedido_id}/status")
def atualizar_status_pedido(
    pedido_id: int, payload: AtualizarStatusPedidoRequest
):
    """Endpoint para atualização do status de produção do pedido."""
    try:
        use_case = AtualizarStatusPedidoUseCase(pedido_repo)
        pedido = use_case.executar(
            pedido_id=pedido_id, novo_status=payload.novo_status
        )
        return {"pedido_id": pedido.id, "novo_status": pedido.status}
    except ValueError as err:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=str(err)
        )
