from enum import Enum


class StatusPedido(str, Enum):
    """Status do ciclo de vida sequencial do pedido na cozinha e entrega."""

    CRIADO = "CRIADO"
    AGUARDANDO_PAGAMENTO = "AGUARDANDO_PAGAMENTO"
    EM_PREPARO = "EM_PREPARO"
    PRONTO = "PRONTO"
    ENTREGUE = "ENTREGUE"
    CANCELADO = "CANCELADO"


class CanalPedido(str, Enum):
    """Canais de origem do pedido para multicanalidade."""

    APP = "APP"
    TOTEM = "TOTEM"
    BALCAO = "BALCAO"
    PICKUP = "PICKUP"
    WEB = "WEB"


class PerfilUsuario(str, Enum):
    """Perfis de acesso e permissões dos usuários do sistema (RBAC)."""

    CLIENTE = "CLIENTE"
    ATENDENTE = "ATENDENTE"
    COZINHEIRO = "COZINHEIRO"
    GERENTE = "GERENTE"
    MATRIZ = "MATRIZ"


class InfraestruturaFranquia(str, Enum):
    """Capacidade operacional da infraestrutura de cada franquia."""

    COZINHA_COMPLETA = "COZINHA_COMPLETA"
    REDUZIDA = "REDUZIDA"
