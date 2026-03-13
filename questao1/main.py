from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from questao1.presentation.api.livro_routes import router
import uvicorn


app = FastAPI(
    title="Biblioteca Virtual API",
    description="API RESTful para gerenciamento de biblioteca virtual",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.get("/", tags=["Root"])
def root():
    return {
        "mensagem": "Bem-vindo à Biblioteca Virtual API",
        "versao": "2.0.0",
        "documentacao": {
            "swagger": "/docs",
            "redoc": "/redoc"
        }
    }


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy", "service": "biblioteca-api"}


if __name__ == "__main__":
    print("\n📚 Iniciando API da Biblioteca Virtual...")
    print("🌐 Servidor: http://localhost:8000")
    print("📖 Documentação: http://localhost:8000/docs\n")
    
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
