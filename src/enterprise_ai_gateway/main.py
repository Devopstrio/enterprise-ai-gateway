from fastapi import FastAPI
from .api.routes import router

app = FastAPI(
    title="enterprise-ai-gateway",
    description="Enterprise Multi-Model AI Gateway, Semantic Caching & Security Guardrails Engine",
    version="1.0.0"
)

app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.enterprise_ai_gateway.main:app", host="0.0.0.0", port=8080, reload=True)
