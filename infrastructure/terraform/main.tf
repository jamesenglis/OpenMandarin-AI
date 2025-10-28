terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 4.0"
    }
  }
}

provider "aws" {
  region = "us-east-1"
}

resource "aws_ecr_repository" "openmandarin" {
  name = "openmandarin-ai"
}

resource "aws_ecs_cluster" "main" {
  name = "openmandarin-cluster"
}

output "ecr_repository_url" {
  value = aws_ecr_repository.openmandarin.repository_url
}
