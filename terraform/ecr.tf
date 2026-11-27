resource "aws_ecr_repository" "devpulse" {
  name                 = "devpulse"
  image_tag_mutability = "MUTABLE"

  # AWS automatically image me vulnerabilities scan karega jab bhi push hogi
  image_scanning_configuration {
    scan_on_push = true
  }

  tags = {
    Name    = "${var.project_name}-ecr"
    Project = var.project_name
  }
}

output "ecr_repository_url" {
  description = "AWS ECR Repository URL"
  value       = aws_ecr_repository.devpulse.repository_url
}