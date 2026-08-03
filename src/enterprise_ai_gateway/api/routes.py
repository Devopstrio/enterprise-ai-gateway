from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Dict, Any
from ..gateway.llm_router import LLMRouter, LLMRoutingResult
from ..gateway.semantic_cache import SemanticCache, CacheLookupResult
from ..gateway.security_guardrails import SecurityGuardrails, GuardrailEvaluationResult

router = APIRouter()
llm_router = LLMRouter()
semantic_cache = SemanticCache()
security_guardrails = SecurityGuardrails()

class RouteRequestPayload(BaseModel):
    model_name: str = "gpt-4o"
    prompt: str = ""

class CacheLookupPayload(BaseModel):
    prompt: str

class GuardrailsPayload(BaseModel):
    prompt: str

@router.get("/health")
def health_check():
    return {"status": "healthy", "service": "enterprise-ai-gateway", "version": "1.0.0"}

@router.post("/api/v1/gateway/route", response_model=LLMRoutingResult)
def route_llm_request(payload: RouteRequestPayload):
    return llm_router.route_llm_request(payload.model_name, payload.prompt)

@router.post("/api/v1/gateway/cache/lookup", response_model=CacheLookupResult)
def lookup_semantic_cache(payload: CacheLookupPayload):
    return semantic_cache.lookup_semantic_cache(payload.prompt)

@router.post("/api/v1/gateway/guardrails/evaluate", response_model=GuardrailEvaluationResult)
def evaluate_security_guardrails(payload: GuardrailsPayload):
    return security_guardrails.evaluate_security_guardrails(payload.prompt)
