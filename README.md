# 🌵 Raízes do Nordeste — API Backend

API RESTful desenvolvida em **Python** utilizando **FastAPI** e princípios de **Clean Architecture** (Arquitetura Limpa) para a gestão de franquias, estoque, pedidos e autenticação da rede **Raízes do Nordeste**.

---

## 📌 Sobre o Projeto

O **Raízes do Nordeste** é uma solução backend desenvolvida para atender às operações multi-canal (atendimento presencial e digital) de uma rede de franquias alimentícias. O sistema gerencia desde o cadastro de usuários e permissões até o fluxo completo de pedidos, atualização de estoque e simulação de pagamentos.

---

## 🏗️ Arquitetura do Sistema

O projeto segue rigorosamente a **Clean Architecture**, garantindo desacoplamento, facilidade de manutenção e testabilidade. O código está organizado nas seguintes camadas:

- `src/domain/`: Núcleo do sistema com Entidades de negócio, Enumeradores e Interfaces (Contratos).
- `src/application/`: Casos de Uso (*Use Cases*) e DTOs com as regras de negócio da aplicação.
- `src/infrastructure/`: Implementação dos repositórios em memória, logs e mock de pagamento.
- `src/api/`: Controladores HTTP (FastAPI), rotas, validações de esquema e middlewares.
- `tests/`: Suíte de testes unitários e de integração automatizados com **Pytest**.

---

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python 3.12+
- **Framework Web:** FastAPI
- **Servidor ASGI:** Uvicorn
- **Validação de Dados:** Pydantic & Email-Validator
- **Autenticação:** PyJWT (Tokens JWT)
- **Testes Automatizados:** Pytest & HTTPX
- **Controle de Versão:** Git & GitHub

---

## 🚀 Como Executar o Projeto Localmente

### Pré-requisitos
- Python 3.10 ou superior instalado.
- Git instalado.

### Passo a Passo

1. **Clonar o repositório:**
   ```bash
   git clone https://github.com/Coffee-Student/Raizes-do-Nordeste-Backend.git
   cd Raizes-do-Nordeste-Backend
   ```

2. **Criar e ativar o ambiente virtual:**
   ```powershell
   # No Windows (PowerShell):
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
   ```bash
   # No Linux / macOS:
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instalar as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Iniciar o servidor de desenvolvimento:**
   ```bash
   uvicorn main:app --reload
   ```
   A API estará acessível em `http:// localhost:8000`.

5. **Acessar a documentação interativa (Swagger UI):**
   Abra o navegador em `http:// localhost:8000/docs`.

---
    
## 🧪 Como Executar os Testes Automatizados

Para rodar a suíte completa de testes automatizados:

```bash
python -m pytest
```

---

## 📁 Estrutura de Diretórios

```text
.
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
├── src/
│   ├── domain/
│   ├── application/
│   ├── infrastructure/
│   └── api/
└── tests/
```