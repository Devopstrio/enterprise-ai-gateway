output "log_group_arn" {
  value       = aws_cloudwatch_log_group.enterprise_ai_gateway_log_group.arn
  description = "Log Group ARN"
}
