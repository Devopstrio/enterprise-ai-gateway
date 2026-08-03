# Frequently Asked Questions (FAQ)

### Q1: What is enterprise-ai-gateway?
`enterprise-ai-gateway` is an enterprise multi-model AI gateway providing dynamic LLM load balancing, vector semantic caching, PII redaction guardrails, and token rate limiting across Azure OpenAI, AWS Bedrock, and GCP Vertex AI.

### Q2: How does semantic caching improve latency and costs?
By storing vector embeddings of previous LLM responses, `SemanticCache` returns instant cached completions for similar prompts, cutting p99 latency to <5ms and reducing token costs.

### Q3: How do I run the Pytest test suite?
Run `pytest -v tests/` in the root directory to execute all unit, integration, and API tests.
