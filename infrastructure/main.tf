terraform {
  required_providers {
    aws = { source = "hashicorp/aws"; version = "~> 5.0" }
  }
}

provider "aws" { region = "eu-central-1" }

# 1. Network Modülü
module "network" {
  source = "./vpc"
}

# 2. Kubernetes Modülü
module "kubernetes" {
  source     = "./eks"
  vpc_id     = module.network.vpc_id
  subnet_ids = module.network.public_subnets
}