import uvicorn

if __name__ == "__main__":
    # Inicializa o servidor ASGI Uvicorn apontando para a aplicação
    uvicorn.run("src.api.app:app", host="0.0.0.0", port=8000, reload=True)
