<div align="center">

<img src="https://raw.githubusercontent.com/Devopstrio/.github/main/assets/Browser_logo.png" height="90"/>

<h1>enterprise-ai-gateway</h1>

<p><strong>Enterprise Multi-Model AI Gateway, Semantic Caching & Security Guardrails Engine</strong></p>

[![Build Status](https://img.shields.io/badge/Build-Passing-10B981?style=flat-square)](https://devopstrio.co.uk)
[![Python Version](https://img.shields.io/badge/Python-3.11%2B-3776AB.svg?style=flat-square)](https://python.org)
[![AI Gateway](https://img.shields.io/badge/AI-Gateway-8B5CF6?style=flat-square)](https://devopstrio.co.uk)
[![Terraform](https://img.shields.io/badge/IaC-OpenTofu_1.8.5-FF5733?style=flat-square)](https://opentofu.org)

</div>

---

## Executive Summary

The **enterprise-ai-gateway** repository provides a unified multi-model LLM gateway and security reverse proxy for enterprise AI workloads. It handles dynamic load balancing across Azure OpenAI, AWS Bedrock, and GCP Vertex AI, vector similarity semantic caching, and real-time PII redaction guardrails.

## Business Problem

Direct application coupling to cloud LLM providers creates operational security and cost risks:
- **Uncontrolled Token Spend**: Lack of response caching causes duplicate API calls for identical prompt queries.
- **Data Privacy Violations**: Unsanitized user inputs risk leaking PII sensitive data to external AI models.
- **Provider Outage Vulnerability**: Hardcoding single LLM provider endpoints leads to application downtime during service outages.

## Business Value

- **Multi-Provider LLM Router**: Load balances requests across Azure OpenAI, AWS Bedrock, and GCP Vertex AI with sub-second failover.
- **Semantic Vector Cache**: Instant <5ms responses for cached completions, reducing token costs by up to 40%.
- **Zero Trust Security Guardrails**: Real-time PII redaction, prompt injection shielding, and token rate limiting.

## Architecture

![Architecture Diagram](images/architecture_drawio.png)

### High-Level Execution Sequence

```mermaid
graph TD
    ClientApps["Enterprise Applications / AI Agents"] --> SecurityGuardrails["PII & Security Guardrails Engine"]
    SecurityGuardrails --> SemanticCache["Semantic Response Vector Cache"]
    SemanticCache --> LLMRouter["Multi-Provider LLM Router & Load Balancer"]
    LLMRouter --> MultiCloudLLMs["Azure OpenAI / AWS Bedrock / GCP Vertex AI Mesh"]
```

## Core Components

- **LLM Router (`src/enterprise_ai_gateway/gateway/llm_router.py`)**: Multi-provider routing and load balancing engine.
- **Semantic Cache (`src/enterprise_ai_gateway/gateway/semantic_cache.py`)**: Vector similarity cache lookup engine.
- **Security Guardrails (`src/enterprise_ai_gateway/gateway/security_guardrails.py`)**: PII sanitizer and prompt safety evaluator.
- **FastAPI Async Gateway API (`src/enterprise_ai_gateway/api/routes.py`)**: REST endpoints for routing, cache lookup, and guardrail evaluation.

## Repository Structure

```
enterprise-ai-gateway/
├── .github/                            # CI/CD workflows, issue & PR templates, CODEOWNERS
├── architecture/                       # Mermaid sequence flow diagrams
├── deployment/                         # Kubernetes manifests & Kustomize environment overlays
├── docs/                               # Enterprise architectural, deployment, & operational guides
├── examples/                           # Real-world request/response JSON payloads
├── images/                             # High-resolution architecture & workflow diagrams
├── src/enterprise_ai_gateway/          # Python Gateway source (api, core, gateway)
├── terraform/                          # Multi-cloud OpenTofu / Terraform IaC modules
├── tests/                              # Unit, integration, and API test suites
├── Dockerfile                          # Container build specification
├── docker-compose.yml                  # Multi-container local orchestration
├── pyproject.toml                      # PEP 621 package configuration
└── README.md                           # Accelerator documentation manual
```

## Capabilities

- **Dynamic Model Failover**: Automatic fallback routing between Azure OpenAI, AWS Bedrock, and GCP Vertex AI endpoints.
- **Vector Embedding Caching**: Cosine similarity cache matching for zero-latency prompt responses.
- **PII & Data Shielding**: Instant regex and entity redaction of sensitive credentials and SSN/credit card data.
- **Multi-Cloud IaC Automation**: OpenTofu and Terraform modules for AWS VPC, IAM, ECS, and CloudWatch metrics.

## Technology Stack

- **Core Gateway Engine**: Python 3.11+, FastAPI 0.110+, Pydantic v2
- **Infrastructure as Code**: OpenTofu 1.8.5 / Terraform 1.6+
- **Containerization**: Docker, Docker Compose, Kubernetes 1.28+
- **Quality Assurance**: Pytest 8.0+, GitHub Actions CI

## Implementation

```bash
# Clone repository
git clone https://github.com/Devopstrio/enterprise-ai-gateway.git
cd enterprise-ai-gateway

# Install in editable mode
pip install -e .[dev]

# Run automated unit and integration tests
pytest -v tests/
```

## Deployment

### OpenTofu / Terraform Provisioning

```bash
cd terraform
tofu init
tofu plan
tofu apply -auto-approve
```

### Kubernetes Kustomize Deployment

```bash
kubectl apply -k deployment/kubernetes/overlays/prod/
```

## API Reference

- `GET /health` &mdash; Returns AI gateway service health status and version.
- `POST /api/v1/gateway/route` &mdash; Routes multi-provider LLM requests dynamically.
- `POST /api/v1/gateway/cache/lookup` &mdash; Performs vector similarity semantic cache lookup.
- `POST /api/v1/gateway/guardrails/evaluate` &mdash; Evaluates prompt safety and PII redaction rules.

## Examples

- [`examples/llm-routing/`](examples/llm-routing/) &mdash; LLM routing payload
- [`examples/semantic-caching/`](examples/semantic-caching/) &mdash; Semantic caching payload
- [`examples/guardrail-validation/`](examples/guardrail-validation/) &mdash; Guardrail validation payload

## Security

Refer to [`SECURITY.md`](SECURITY.md) for reporting security vulnerabilities. The gateway enforces TLS 1.3 encryption, API key sanitization, and automated PII data scrubbing.

## Observability

The platform exports structured CloudWatch log groups (`/aws/enterprise-ai-gateway/enterprise-ai-gateway`) and metric alarms when PII or security guardrail violations occur.

## Scalability

Horizontal pod autoscaling (HPA) overlays scale gateway controller replicas dynamically based on active LLM prompt request throughput.

## Multi-cloud Strategy

Infrastructure blueprints support AWS ECS/VPC deployment with modular extensions for GCP Cloud Run and Azure Container Apps gateway instances.

## Roadmap

See [`docs/Roadmap.md`](docs/Roadmap.md) for upcoming milestones including enterprise team token budgeting quotas and SSE streaming reverse proxy capabilities.

## Contribution

See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) for community standards and contribution workflows.

---

<div align="center">
© 2026 Devopstrio — Engineering the Autonomous Enterprise.
</div>
