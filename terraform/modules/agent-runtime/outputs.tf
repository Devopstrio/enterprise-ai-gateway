output "cluster_id" {
  value       = aws_ecs_cluster.enterprise_ai_gateway_cluster.id
  description = "ECS Cluster ID"
}
