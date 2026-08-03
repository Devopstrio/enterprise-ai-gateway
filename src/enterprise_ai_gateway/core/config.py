import os
from pydantic import BaseModel

class EnterpriseAIGatewaySettings(BaseModel):
    app_name: str = "Enterprise Multi-Model AI Gateway Engine"
    environment: str = os.getenv("ENVIRONMENT", "production")
    port: int = int(os.getenv("PORT", "8080"))
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    default_model_provider: str = os.getenv("DEFAULT_MODEL_PROVIDER", "azure-openai")
