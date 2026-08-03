resource "aws_cloudwatch_metric_alarm" "pii_breach_alarm" {
  alarm_name          = "enterprise-ai-gateway-pii-breach-warning"
  comparison_operator = "GreaterThanOrEqualToThreshold"
  evaluation_periods  = 1
  metric_name         = "PIIDetectionCount"
  namespace           = "Devopstrio/EnterpriseAIGateway"
  period              = 60
  statistic           = "Sum"
  threshold           = 1
  alarm_description   = "Alarm when PII or security guardrail violations are detected at the AI gateway"
}
