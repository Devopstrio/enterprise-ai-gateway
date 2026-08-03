# Enterprise AI Gateway Implementation Guide

This guide details how to integrate and use the `enterprise-ai-gateway` Python SDK.

## 1. Route Multi-Provider LLM Requests

```python
from enterprise_ai_gateway import LLMRouter

router = LLMRouter()
res = router.route_llm_request(model_name="gpt-4o", prompt="Generate Terraform infrastructure")
print(f"Request ID: {res.request_id} | Provider: {res.target_provider} | Latency: {res.latency_ms}ms")
```

## 2. Lookup Semantic Vector Cache

```python
from enterprise_ai_gateway import SemanticCache

cache = SemanticCache()
res = cache.lookup_semantic_cache("Explain Kubernetes container orchestration")
print(f"Cache Hit: {res.cache_hit} | Similarity: {res.similarity_score} | Response: {res.cached_response}")
```

## 3. Evaluate Security & PII Guardrails

```python
from enterprise_ai_gateway import SecurityGuardrails

guardrails = SecurityGuardrails()
res = guardrails.evaluate_security_guardrails("Customer SSN is 000-11-2222")
print(f"Is Safe: {res.is_safe} | PII Detected: {res.pii_detected} | Sanitized: {res.sanitized_prompt}")
```
