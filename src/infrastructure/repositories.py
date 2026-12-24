from typing import Dict, List, Optional

from src.domain.entities import (
    CardapioFranquia,
    EstoqueFranquia,
    Franquia,
    Pagamento,
    Pedido,
    Produto,
    Usuario,
)
from src.domain.interfaces import (
    ICardapioFranquiaRepository,
    IEstoqueFranquiaRepository,
    IFranquiaRepository,
    IPagamentoRepository,
    IPedidoRepository,
    IProdutoRepository,
    IUsuarioRepository,
)


class UsuarioRepositoryMemory(IUsuarioRepository):
    """Implementação em memória do repositório de Usuários."""

    def __init__(self) -> None:
        self._usuarios: Dict[int, Usuario] = {}
        self._proximo_id: int = 1

    def salvar(self, usuario: Usuario) -> Usuario:
        if usuario.id is None:
            usuario.id = self._proximo_id
            self._proximo_id += 1
        self._usuarios[usuario.id] = usuario
        return usuario
    
    def buscar_por_id(self, usuario_id: int) -> Optional[Usuario]:
        return self._usuarios.get(usuario_id)

    def buscar_por_email(self, email: str) -> Optional[Usuario]:
        for usuario in self._usuarios.values():
            if usuario.email.lower() == email.lower():
                return usuario
        return None


class FranquiaRepositoryMemory(IFranquiaRepository):
    """Implementação em memória do repositório de Franquias."""

    def __init__(self) -> None:
        self._franquias: Dict[int, Franquia] = {}

    def adicionar(self, franquia: Franquia) -> Franquia:
        if franquia.id is not None:
            self._franquias[franquia.id] = franquia
        return franquia

    def buscar_por_id(self, franquia_id: int) -> Optional[Franquia]:
        return self._franquias.get(franquia_id)

    def listar_todas(self) -> List[Franquia]:
        return list(self._franquias.values())


class ProdutoRepositoryMemory(IProdutoRepository):
    """Implementação em memória do repositório do catálogo de Produtos."""

    def __init__(self) -> None:
        self._produtos: Dict[int, Produto] = {}

    def adicionar(self, produto: Produto) -> Produto:
        if produto.id is not None:
            self._produtos[produto.id] = produto
        return produto

    def buscar_por_id(self, produto_id: int) -> Optional[Produto]:
        return self._produtos.get(produto_id)

    def listar_todos(self) -> List[Produto]:
        return list(self._produtos.values())


class CardapioFranquiaRepositoryMemory(ICardapioFranquiaRepository):
    """Implementação em memória do cardápio das franquias."""

    def __init__(self) -> None:
        self._cardapios: List[CardapioFranquia] = []

    def adicionar(self, cardapio: CardapioFranquia) -> CardapioFranquia:
        self._cardapios.append(cardapio)
        return cardapio

    def listar_por_franquia(self, franquia_id: int) -> List[CardapioFranquia]:
        return [
            c
            for c in self._cardapios
            if c.franquia_id == franquia_id and c.disponivel
        ]


class EstoqueFranquiaRepositoryMemory(IEstoqueFranquiaRepository):
    """Implementação em memória do saldo de estoque por franquia."""

    def __init__(self) -> None:
        self._estoques: Dict[str, EstoqueFranquia] = {}

    def _gerar_chave(self, franquia_id: int, produto_id: int) -> str:
        return f"{franquia_id}_{produto_id}"

    def adicionar_ou_atualizar(
        self, estoque: EstoqueFranquia
    ) -> EstoqueFranquia:
        chave = self._gerar_chave(estoque.franquia_id, estoque.produto_id)
        self._estoques[chave] = estoque
        return estoque

    def buscar_saldo(
        self, franquia_id: int, produto_id: int
    ) -> Optional[EstoqueFranquia]:
        chave = self._gerar_chave(franquia_id, produto_id)
        return self._estoques.get(chave)

    def atualizar_saldo(
        self, franquia_id: int, produto_id: int, quantidade: int
    ) -> EstoqueFranquia:
        chave = self._gerar_chave(franquia_id, produto_id)
        estoque = self._estoques.get(chave)
        if not estoque:
            estoque = EstoqueFranquia(
                id=None,
                franquia_id=franquia_id,
                produto_id=produto_id,
                quantidade_atual=0,
            )
        estoque.quantidade_atual += quantidade
        self._estoques[chave] = estoque
        return estoque


class PedidoRepositoryMemory(IPedidoRepository):
    """Implementação em memória do repositório de Pedidos."""

    def __init__(self) -> None:
        self._pedidos: Dict[int, Pedido] = {}
        self._proximo_id: int = 1

    def salvar(self, pedido: Pedido) -> Pedido:
        if pedido.id is None:
            pedido.id = self._proximo_id
            self._proximo_id += 1
        self._pedidos[pedido.id] = pedido
        return pedido

    def buscar_por_id(self, pedido_id: int) -> Optional[Pedido]:
        return self._pedidos.get(pedido_id)

    def listar_por_franquia(
        self, franquia_id: int, status: Optional[str] = None
    ) -> List[Pedido]:
        resultado = []
        for p in self._pedidos.values():
            if p.franquia_id == franquia_id:
                if status is None or p.status.value == status:
                    resultado.append(p)
        return resultado

    def atualizar_status(
        self, pedido_id: int, novo_status: str
    ) -> Optional[Pedido]:
        pedido = self.buscar_por_id(pedido_id)
        if pedido:
            from src.domain.enums import StatusPedido

            pedido.status = StatusPedido(novo_status)
        return pedido


class PagamentoRepositoryMemory(IPagamentoRepository):
    """Implementação em memória do repositório de Pagamentos."""

    def __init__(self) -> None:
        self._pagamentos: Dict[int, Pagamento] = {}
        self._proximo_id: int = 1

    def salvar(self, pagamento: Pagamento) -> Pagamento:
        if pagamento.id is None:
            pagamento.id = self._proximo_id
            self._proximo_id += 1
        self._pagamentos[pagamento.id] = pagamento
        return pagamento

    def buscar_por_pedido_id(self, pedido_id: int) -> Optional[Pagamento]:
        for pag in self._pagamentos.values():
            if pag.pedido_id == pedido_id:
                return pag
        return None
