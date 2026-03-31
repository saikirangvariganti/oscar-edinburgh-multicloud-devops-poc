# Oscar Edinburgh Multi-Cloud DevOps POC

Multi-cloud DevOps platform demonstrating infrastructure automation across AWS, Azure, and GCP with unified CI/CD, container orchestration, and observability.

## Architecture

```
+------------------+    +------------------+    +------------------+
|       AWS        |    |      Azure       |    |       GCP        |
|  VPC + EKS + RDS |    |  VNet + AKS      |    |  VPC + GKE       |
+--------+---------+    +--------+---------+    +--------+---------+
         |                       |                       |
         +----------+------------+-----------+-----------+
                    |                        |
            +-------+--------+      +--------+-------+
            |   CI/CD Layer  |      |  Monitoring    |
            | Jenkins + GHA  |      | Prom + Grafana |
            +----------------+      +----------------+
```

## Project Structure

```
.
├── terraform/
│   ├── aws/          # AWS VPC, subnets, security groups, EKS cluster
│   ├── azure/        # Azure VNet, subnets, NSG, AKS cluster
│   └── gcp/          # GCP VPC, subnets, firewall rules, GKE cluster
├── cicd/
│   ├── jenkins/      # Declarative Jenkinsfile with multi-stage pipeline
│   └── github-actions/ # GitHub Actions workflow for Terraform + Docker
├── kubernetes/
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── namespace.yaml
│   └── hpa.yaml
├── docker/
│   ├── Dockerfile
│   └── .dockerignore
├── monitoring/
│   ├── prometheus/   # Prometheus config, alerting rules
│   └── grafana/      # Grafana dashboard JSON, datasource config
├── scripts/
│   ├── health_check.py        # Cross-cloud health checker
│   ├── drift_detector.py      # Terraform drift detection
│   └── log_aggregator.py      # Multi-cloud log aggregation
└── tests/                     # 30+ validation tests
```

## Tech Stack

| Category | Tools |
|----------|-------|
| Cloud Providers | AWS, Azure, GCP |
| IaC | Terraform (modular, remote state) |
| CI/CD | Jenkins, GitHub Actions |
| Containers | Docker, Kubernetes |
| Monitoring | Prometheus, Grafana, CloudWatch |
| Scripting | Python, Bash |
| Config Mgmt | Ansible |

## Quick Start

```bash
# Validate Terraform
cd terraform/aws && terraform init && terraform validate

# Run tests
python -m pytest tests/ -v

# Run health check
python scripts/health_check.py --provider all --dry-run
```

## Key Features

1. **Multi-Cloud IaC**: Terraform modules for AWS VPC/EKS, Azure VNet/AKS, and GCP VPC/GKE with consistent module structure
2. **CI/CD Pipelines**: Jenkins declarative pipeline + GitHub Actions workflow with build/test/scan/deploy stages
3. **Container Platform**: Docker multi-stage builds + Kubernetes manifests with HPA autoscaling
4. **Unified Monitoring**: Prometheus metrics collection, Grafana dashboards, CloudWatch integration
5. **Automation Scripts**: Python health checks, drift detection, and log aggregation across all three clouds

## Author

Sai Kiran Goud Variganti — [GitHub](https://github.com/saikirangvariganti)
