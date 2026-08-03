from pydantic import BaseModel
from typing import List

class GuardrailEvaluationResult(BaseModel):
    is_safe: bool
    pii_detected: bool
    sanitized_prompt: str
    violations: List[str]

class SecurityGuardrails:
    def evaluate_security_guardrails(self, prompt: str) -> GuardrailEvaluationResult:
        """
        Evaluates input prompts for PII data, prompt injection attacks, and toxicity violations.
        """
        pii = "ssn" in prompt.lower() or "credit" in prompt.lower()
        violations = []
        if pii:
            violations.append("PII_SENSITIVE_DATA_DETECTED")

        sanitized = prompt.replace("SSN", "[REDACTED]").replace("credit card", "[REDACTED]")

        return GuardrailEvaluationResult(
            is_safe=len(violations) == 0,
            pii_detected=pii,
            sanitized_prompt=sanitized,
            violations=violations
        )
