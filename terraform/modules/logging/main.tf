resource "aws_cloudwatch_log_group" "enterprise_ai_gateway_log_group" {
  name              = "/aws/enterprise-ai-gateway/enterprise-ai-gateway"
  retention_in_days = 30
}
