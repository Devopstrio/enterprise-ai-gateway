output "role_arn" {
  value       = aws_iam_role.enterprise_ai_gateway_role.arn
  description = "IAM Role ARN"
}
