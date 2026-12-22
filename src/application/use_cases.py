"""Casos de uso e regras de negócio do sistema (src/application/use_cases.py)."""

from typing import List

from src.domain.entities import (
    CardapioFranquia,
    EstoqueFranquia,
    ItemPedido,
    Pedido,
    PerfilUsuario,
    StatusPedido,
    Usuario,
)
from src.domain.enums import CanalPedido
from src.infrastructure.repositories import (
    CardapioFranquiaRepositoryMemory,
    EstoqueFranquiaRepositoryMemory,
    PedidoRepositoryMemory,
    UsuarioRepositoryMemory,
)


class CadastrarUsuarioUseCase:
    """Caso de uso para cadastro de novos usuários."""

    def __init__(self, usuario_repo: UsuarioRepositoryMemory) -> None:
        self.usuario_repo = usuario_repo

    def executar(
        self, nome: str, email: str, senha_hash: str, perfil: PerfilUsuario
    ) -> Usuario:
        """Executa o cadastro de um novo usuário no sistema."""
        if self.usuario_repo.buscar_por_email(email) is not None:
            raise ValueError("E-mail já cadastrado no sistema.")

        novo_usuario = Usuario(
            id=None,
            nome=nome,
            email=email,
            senha_hash=senha_hash,
            perfil=perfil,
        )
        return self.usuario_repo.salvar(novo_usuario)


class AutenticarUsuarioUseCase:
    """Caso de uso para autenticação e login de usuários."""

    def __init__(self, usuario_repo: UsuarioRepositoryMemory) -> None:
        self.usuario_repo = usuario_repo

    def executar(self, email: str, senha_hash: str) -> Usuario:
        """Autentica o usuário validando e-mail e senha."""
        usuario = self.usuario_repo.buscar_por_email(email)
        if usuario is None or usuario.senha_hash != senha_hash:
            raise ValueError("Credenciais inválidas.")
        return usuario


class ListarCardapioFranquiaUseCase:
    """Caso de uso para consulta do cardápio de uma franquia."""

    def __init__(
        self, cardapio_repo: CardapioFranquiaRepositoryMemory
    ) -> None:
        self.cardapio_repo = cardapio_repo

    def executar(self, franquia_id: int) -> List[CardapioFranquia]:
        """Retorna a lista de itens disponíveis do cardápio da franquia."""
        return self.cardapio_repo.listar_por_franquia(franquia_id)


class AtualizarEstoqueFranquiaUseCase:
    """Caso de uso para atualização de estoque de produto na franquia."""

    def __init__(
        self, estoque_repo: EstoqueFranquiaRepositoryMemory
    ) -> None:
        self.estoque_repo = estoque_repo

    def executar(
        self, franquia_id: int, produto_id: int, quantidade: int
    ) -> EstoqueFranquia:
        """Atualiza a quantidade de saldo em estoque de um produto."""
        estoque = EstoqueFranquia(
            id=None,
            franquia_id=franquia_id,
            produto_id=produto_id,
            quantidade_atual=quantidade,
        )
        return self.estoque_repo.adicionar_ou_atualizar(estoque)


class CriarPedidoUseCase:
    """Caso de uso para criação e validação de um novo pedido."""

    def __init__(
        self,
        pedido_repo: PedidoRepositoryMemory,
        estoque_repo: EstoqueFranquiaRepositoryMemory,
    ) -> None:
        self.pedido_repo = pedido_repo
        self.estoque_repo = estoque_repo

    def executar(
        self,
        cliente_id: int,
        franquia_id: int,
        itens: List[ItemPedido],
        canal_pedido: CanalPedido = CanalPedido.APP,
    ) -> Pedido:
        """Valida estoque, realiza baixa e registra o novo pedido."""
        for item in itens:
            saldo = self.estoque_repo.buscar_saldo(franquia_id, item.produto_id)
            if saldo is None or saldo.quantidade_atual < item.quantidade:
                raise ValueError(
                    f"Estoque insuficiente para o produto ID {item.produto_id}."
                )

        for item in itens:
            saldo = self.estoque_repo.buscar_saldo(franquia_id, item.produto_id)
            if saldo:
                saldo.quantidade_atual -= item.quantidade

        valor_total = sum(
            item.subtotal for item in itens if item.subtotal is not None
        )

        novo_pedido = Pedido(
            id=None,
            cliente_id=cliente_id,
            franquia_id=franquia_id,
            itens=itens,
            canal_pedido=canal_pedido,
            status=StatusPedido.CRIADO,
            valor_total=valor_total,
        )
        return self.pedido_repo.salvar(novo_pedido)


class AtualizarStatusPedidoUseCase:
    """Caso de uso para atualização do ciclo de vida do pedido."""

    def __init__(self, pedido_repo: PedidoRepositoryMemory) -> None:
        self.pedido_repo = pedido_repo

    def executar(self, pedido_id: int, novo_status: StatusPedido) -> Pedido:
        """Atualiza o status de um pedido existente."""
        pedido = self.pedido_repo.buscar_por_id(pedido_id)
        if pedido is None:
            raise ValueError("Pedido não encontrado.")

        pedido.status = novo_status
        return self.pedido_repo.salvar(pedido)
