variable "vpc_id" {}
variable "subnet_ids" {}

# EKS Cluster Tanımı
resource "aws_eks_cluster" "scholar_cluster" {
  name     = "scholarstream-cluster"
  role_arn = aws_iam_role.cluster_role.arn

  vpc_config {
    subnet_ids = var.subnet_ids
  }
}

# IAM Role (EKS'nin AWS kaynaklarını yönetebilmesi için)
resource "aws_iam_role" "cluster_role" {
  name = "scholarstream-cluster-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Action = "sts:AssumeRole"
      Effect = "Allow"
      Principal = { Service = "eks.amazonaws.com" }
    }]
  })
}

# Çıktı: K8s ile bağlantı kurmak için gerekli
output "cluster_endpoint" { value = aws_eks_cluster.scholar_cluster.endpoint }