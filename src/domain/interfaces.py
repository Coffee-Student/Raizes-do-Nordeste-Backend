from abc import ABC, abstractmethod
from typing import List, Optional

from src.domain.entities import (
    CardapioFranquia,
    EstoqueFranquia,
    Franquia,
    Pagamento,
    Pedido,
    Produto,
    Usuario,
)


class IUsuarioRepository(ABC):
    """Contrato de persistência de usuários."""

    @abstractmethod
    def salvar(self, usuario: Usuario) -> Usuario:
        pass

    @abstractmethod
    def buscar_por_id(self, usuario_id: int) -> Optional[Usuario]:
        pass

    @abstractmethod
    def buscar_por_email(self, email: str) -> Optional[Usuario]:
        pass


class IFranquiaRepository(ABC):
    """Contrato de persistência de franquias."""

    @abstractmethod
    def buscar_por_id(self, franquia_id: int) -> Optional[Franquia]:
        pass

    @abstractmethod
    def listar_todas(self) -> List[Franquia]:
        pass


class IProdutoRepository(ABC):
    """Contrato de persistência do catálogo global de produtos."""

    @abstractmethod
    def buscar_por_id(self, produto_id: int) -> Optional[Produto]:
        pass

    @abstractmethod
    def listar_todos(self) -> List[Produto]:
        pass


class ICardapioFranquiaRepository(ABC):
    """Contrato de consulta do cardápio local da franquia."""

    @abstractmethod
    def listar_por_franquia(self, franquia_id: int) -> List[CardapioFranquia]:
        pass


class IEstoqueFranquiaRepository(ABC):
    """Contrato de controle e movimentação de estoque da franquia."""

    @abstractmethod
    def buscar_saldo(
        self, franquia_id: int, produto_id: int
    ) -> Optional[EstoqueFranquia]:
        pass

    @abstractmethod
    def atualizar_saldo(
        self, franquia_id: int, produto_id: int, quantidade: int
    ) -> EstoqueFranquia:
        pass


class IPedidoRepository(ABC):
    """Contrato de gerenciamento e alteração de status de pedidos."""

    @abstractmethod
    def salvar(self, pedido: Pedido) -> Pedido:
        pass

    @abstractmethod
    def buscar_por_id(self, pedido_id: int) -> Optional[Pedido]:
        pass

    @abstractmethod
    def listar_por_franquia(
        self, franquia_id: int, status: Optional[str] = None
    ) -> List[Pedido]:
        pass

    @abstractmethod
    def atualizar_status(
        self, pedido_id: int, novo_status: str
    ) -> Optional[Pedido]:
        pass


class IPagamentoRepository(ABC):
    """Contrato de registro de transações de pagamento."""

    @abstractmethod
    def salvar(self, pagamento: Pagamento) -> Pagamento:
        pass

    @abstractmethod
    def buscar_por_pedido_id(self, pedido_id: int) -> Optional[Pagamento]:
        pass
