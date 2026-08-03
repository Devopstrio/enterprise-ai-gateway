from src.enterprise_ai_gateway.gateway.llm_router import LLMRouter

def test_route_llm_request():
    router = LLMRouter()
    res = router.route_llm_request("gpt-4o", "Hello AI")

    assert res.target_provider == "azure-openai"
    assert res.target_model == "gpt-4o"
    assert res.status == "ROUTED"
