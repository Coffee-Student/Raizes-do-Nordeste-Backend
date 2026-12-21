"""Entidades de Domínio da aplicação (src/domain/entities.py)."""

import uuid
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

from src.domain.enums import (
    CanalPedido,
    InfraestruturaFranquia,
    PerfilUsuario,
    StatusPedido,
)


@dataclass
class Usuario:
    """Usuário cadastrado no sistema."""

    id: Optional[int]
    nome: str
    email: str
    senha_hash: str
    perfil: PerfilUsuario
    telefone: Optional[str] = None
    pontos_fidelidade: int = 0
    consentimento_lgpd: bool = False
    data_consentimento: Optional[datetime] = None


@dataclass
class Franquia:
    """Unidade franqueada da rede."""

    id: Optional[int]
    nome: str
    endereco: str
    infraestrutura: InfraestruturaFranquia
    ativo: bool = True


@dataclass
class Produto:
    """Item do catálogo global de produtos."""

    id: Optional[int]
    nome: str
    descricao: str
    preco_base: float
    categoria: str
    ativo: bool = True


@dataclass
class CardapioFranquia:
    """Disponibilidade e preço local do produto na franquia."""

    id: Optional[int]
    franquia_id: int
    produto_id: int
    preco_local: float
    disponivel: bool = True


@dataclass
class EstoqueFranquia:
    """Saldo de estoque do produto na franquia."""

    id: Optional[int]
    franquia_id: int
    produto_id: int
    quantidade_atual: int
    quantidade_minima: int = 5


@dataclass
class ItemPedido:
    """Item individual de um pedido."""

    produto_id: int
    quantidade: int
    preco_unitario: float
    id: Optional[int] = None
    subtotal: Optional[float] = None

    def __post_init__(self) -> None:
        if self.subtotal is None:
            self.subtotal = self.quantidade * self.preco_unitario


@dataclass
class Pedido:
    """Representação do pedido no multicanal do sistema."""

    cliente_id: int
    franquia_id: int
    itens: List[ItemPedido] = field(default_factory=list)
    id: Optional[int] = None
    codigo_pedido: Optional[str] = None
    canal_pedido: CanalPedido = CanalPedido.APP
    status: StatusPedido = StatusPedido.CRIADO
    valor_total: Optional[float] = None
    criado_em: Optional[datetime] = None
    atualizado_em: Optional[datetime] = None

    def __post_init__(self) -> None:
        if self.codigo_pedido is None:
            self.codigo_pedido = f"PED-{uuid.uuid4().hex[:8].upper()}"
        if self.valor_total is None and self.itens:
            self.valor_total = sum(
                item.subtotal for item in self.itens if item.subtotal is not None
            )


@dataclass
class Pagamento:
    """Registro financeiro de pagamento do pedido."""

    id: Optional[int]
    pedido_id: int
    valor: float
    metodo_pagamento: str
    status: str
    transacao_externa_id: Optional[str] = None
    processado_em: Optional[datetime] = None
