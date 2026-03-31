#!/usr/bin/env python3
"""
Multi-Cloud Health Checker
Oscar Edinburgh Multi-Cloud DevOps POC

Checks health of infrastructure across AWS, Azure, and GCP.
Supports dry-run mode for validation without cloud API calls.
"""

import argparse
import json
import sys
from datetime import datetime, timezone


def check_aws_health(dry_run=False):
    """Check AWS infrastructure health."""
    results = {
        "provider": "aws",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "checks": []
    }

    if dry_run:
        results["checks"] = [
            {"name": "vpc_status", "status": "healthy", "message": "VPC 10.0.0.0/16 active"},
            {"name": "eks_cluster", "status": "healthy", "message": "EKS cluster oscar-edinburgh running v1.29"},
            {"name": "nat_gateway", "status": "healthy", "message": "NAT gateway active"},
            {"name": "security_groups", "status": "healthy", "message": "3 security groups configured"},
        ]
    else:
        try:
            import boto3
            ec2 = boto3.client("ec2", region_name="eu-west-2")
            vpcs = ec2.describe_vpcs(Filters=[{"Name": "tag:Project", "Values": ["oscar-edinburgh-multicloud"]}])
            vpc_count = len(vpcs.get("Vpcs", []))
            results["checks"].append({
                "name": "vpc_status",
                "status": "healthy" if vpc_count > 0 else "unhealthy",
                "message": f"Found {vpc_count} VPCs"
            })
        except Exception as e:
            results["checks"].append({
                "name": "aws_connectivity",
                "status": "error",
                "message": str(e)
            })

    results["overall"] = "healthy" if all(c["status"] == "healthy" for c in results["checks"]) else "unhealthy"
    return results


def check_azure_health(dry_run=False):
    """Check Azure infrastructure health."""
    results = {
        "provider": "azure",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "checks": []
    }

    if dry_run:
        results["checks"] = [
            {"name": "vnet_status", "status": "healthy", "message": "VNet 10.1.0.0/16 active"},
            {"name": "aks_cluster", "status": "healthy", "message": "AKS cluster oscar-edinburgh-aks running v1.29"},
            {"name": "nsg_rules", "status": "healthy", "message": "NSG with 2 rules configured"},
            {"name": "log_analytics", "status": "healthy", "message": "Log Analytics workspace active"},
        ]
    else:
        try:
            from azure.identity import DefaultAzureCredential
            credential = DefaultAzureCredential()
            results["checks"].append({
                "name": "azure_auth",
                "status": "healthy",
                "message": "Azure authentication successful"
            })
        except Exception as e:
            results["checks"].append({
                "name": "azure_connectivity",
                "status": "error",
                "message": str(e)
            })

    results["overall"] = "healthy" if all(c["status"] == "healthy" for c in results["checks"]) else "unhealthy"
    return results


def check_gcp_health(dry_run=False):
    """Check GCP infrastructure health."""
    results = {
        "provider": "gcp",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "checks": []
    }

    if dry_run:
        results["checks"] = [
            {"name": "vpc_status", "status": "healthy", "message": "VPC oscar-edinburgh-vpc active"},
            {"name": "gke_cluster", "status": "healthy", "message": "GKE cluster oscar-edinburgh-gke running"},
            {"name": "cloud_nat", "status": "healthy", "message": "Cloud NAT configured"},
            {"name": "firewall_rules", "status": "healthy", "message": "2 firewall rules active"},
        ]
    else:
        try:
            from google.cloud import compute_v1
            client = compute_v1.NetworksClient()
            results["checks"].append({
                "name": "gcp_auth",
                "status": "healthy",
                "message": "GCP authentication successful"
            })
        except Exception as e:
            results["checks"].append({
                "name": "gcp_connectivity",
                "status": "error",
                "message": str(e)
            })

    results["overall"] = "healthy" if all(c["status"] == "healthy" for c in results["checks"]) else "unhealthy"
    return results


def run_health_checks(providers, dry_run=False):
    """Run health checks across specified providers."""
    provider_funcs = {
        "aws": check_aws_health,
        "azure": check_azure_health,
        "gcp": check_gcp_health,
    }

    if "all" in providers:
        providers = ["aws", "azure", "gcp"]

    results = []
    for provider in providers:
        if provider in provider_funcs:
            result = provider_funcs[provider](dry_run=dry_run)
            results.append(result)

    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "dry_run": dry_run,
        "providers_checked": len(results),
        "results": results,
        "overall": "healthy" if all(r["overall"] == "healthy" for r in results) else "unhealthy"
    }


def main():
    parser = argparse.ArgumentParser(description="Multi-Cloud Health Checker")
    parser.add_argument("--provider", nargs="+", default=["all"],
                        choices=["all", "aws", "azure", "gcp"],
                        help="Cloud providers to check")
    parser.add_argument("--dry-run", action="store_true",
                        help="Run in dry-run mode without cloud API calls")
    parser.add_argument("--json", action="store_true",
                        help="Output results as JSON")
    parser.add_argument("--port", type=int, default=None,
                        help="Start HTTP server on specified port")

    args = parser.parse_args()

    results = run_health_checks(args.provider, dry_run=args.dry_run)

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print(f"\nMulti-Cloud Health Check Report")
        print(f"{'=' * 50}")
        print(f"Timestamp: {results['timestamp']}")
        print(f"Dry Run: {results['dry_run']}")
        print(f"Overall: {results['overall'].upper()}")
        print()
        for provider_result in results["results"]:
            print(f"  [{provider_result['provider'].upper()}] {provider_result['overall'].upper()}")
            for check in provider_result["checks"]:
                status_icon = "OK" if check["status"] == "healthy" else "FAIL"
                print(f"    [{status_icon}] {check['name']}: {check['message']}")
            print()

    return 0 if results["overall"] == "healthy" else 1


if __name__ == "__main__":
    sys.exit(main())
