from src.enterprise_ai_gateway.gateway.semantic_cache import SemanticCache

def test_lookup_semantic_cache():
    cache = SemanticCache()
    res = cache.lookup_semantic_cache("Explain Kubernetes containers")

    assert res.cache_hit is True
    assert res.similarity_score > 0.90
    assert "orchestration" in res.cached_response
