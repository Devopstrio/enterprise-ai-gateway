output "alarm_arn" {
  value       = aws_cloudwatch_metric_alarm.pii_breach_alarm.arn
  description = "CloudWatch Alarm ARN"
}
