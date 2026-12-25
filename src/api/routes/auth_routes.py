from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, EmailStr

from src.application.use_cases import (
    AutenticarUsuarioUseCase,
    CadastrarUsuarioUseCase,
)
from src.domain.entities import PerfilUsuario
from src.infrastructure.repositories import UsuarioRepositoryMemory

# Instância compartilhada do repositório
usuario_repo = UsuarioRepositoryMemory()

router = APIRouter(prefix="/auth", tags=["Autenticação"])


class CadastrarUsuarioRequest(BaseModel):
    """Modelo de dados para requisição de cadastro de usuário."""

    nome: str
    email: EmailStr
    senha: str
    perfil: PerfilUsuario


class LoginRequest(BaseModel):
    """Modelo de dados para requisição de autenticação."""

    email: EmailStr
    senha: str


@router.post("/cadastrar", status_code=status.HTTP_201_CREATED)
def cadastrar_usuario(payload: CadastrarUsuarioRequest):
    """Endpoint para cadastro de novos usuários."""
    try:
        use_case = CadastrarUsuarioUseCase(usuario_repo)
        usuario = use_case.executar(
            nome=payload.nome,
            email=payload.email,
            senha_hash=payload.senha,
            perfil=payload.perfil,
        )
        return {
            "id": usuario.id,
            "nome": usuario.nome,
            "email": usuario.email,
        }
    except ValueError as err:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(err),
        )


@router.post("/login")
def login(payload: LoginRequest):
    """Endpoint para autenticação de usuários."""
    try:
        use_case = AutenticarUsuarioUseCase(usuario_repo)
        usuario = use_case.executar(
            email=payload.email,
            senha_hash=payload.senha,
        )
        return {
            "mensagem": "Autenticado com sucesso",
            "usuario_id": usuario.id,
            "perfil": usuario.perfil,
        }
    except ValueError as err:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(err),
        )
