from fastapi.testclient import TestClient
from src.enterprise_ai_gateway.main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_route_llm_endpoint():
    payload = {"model_name": "gpt-4o", "prompt": "Synthesize infrastructure code"}
    response = client.post("/api/v1/gateway/route", json=payload)
    assert response.status_code == 200
    assert response.json()["status"] == "ROUTED"

def test_guardrails_evaluate_endpoint():
    payload = {"prompt": "User SSN is 000-11-2222"}
    response = client.post("/api/v1/gateway/guardrails/evaluate", json=payload)
    assert response.status_code == 200
    assert response.json()["pii_detected"] is True
