output "vpc_id" {
  value       = aws_vpc.enterprise_ai_gateway_vpc.id
  description = "Provisioned VPC ID"
}
