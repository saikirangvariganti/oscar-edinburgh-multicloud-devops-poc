#!/usr/bin/env python3
"""
Multi-Cloud Log Aggregator
Oscar Edinburgh Multi-Cloud DevOps POC

Aggregates and normalises logs from AWS CloudWatch, Azure Log Analytics,
and GCP Cloud Logging into a unified format.
"""

import argparse
import json
import sys
from datetime import datetime, timezone


def normalise_log_entry(provider, raw_entry):
    """Normalise a log entry to a standard format."""
    return {
        "timestamp": raw_entry.get("timestamp", datetime.now(timezone.utc).isoformat()),
        "provider": provider,
        "severity": raw_entry.get("severity", "INFO"),
        "source": raw_entry.get("source", "unknown"),
        "message": raw_entry.get("message", ""),
        "metadata": raw_entry.get("metadata", {})
    }


def fetch_aws_logs(dry_run=False, limit=100):
    """Fetch logs from AWS CloudWatch."""
    if dry_run:
        return [
            normalise_log_entry("aws", {
                "timestamp": "2026-03-31T10:00:00Z",
                "severity": "INFO",
                "source": "eks/oscar-edinburgh",
                "message": "EKS cluster health check passed",
                "metadata": {"cluster": "oscar-edinburgh", "region": "eu-west-2"}
            }),
            normalise_log_entry("aws", {
                "timestamp": "2026-03-31T10:01:00Z",
                "severity": "WARNING",
                "source": "vpc/flow-logs",
                "message": "Rejected connection from 203.0.113.42:443",
                "metadata": {"vpc_id": "vpc-0abc123", "action": "REJECT"}
            }),
        ]
    else:
        try:
            import boto3
            client = boto3.client("logs", region_name="eu-west-2")
            # Production implementation would query CloudWatch Logs Insights
            return []
        except Exception as e:
            return [normalise_log_entry("aws", {
                "severity": "ERROR",
                "source": "log-aggregator",
                "message": f"Failed to fetch AWS logs: {e}"
            })]


def fetch_azure_logs(dry_run=False, limit=100):
    """Fetch logs from Azure Log Analytics."""
    if dry_run:
        return [
            normalise_log_entry("azure", {
                "timestamp": "2026-03-31T10:00:30Z",
                "severity": "INFO",
                "source": "aks/oscar-edinburgh-aks",
                "message": "AKS node pool autoscaling: 2 -> 3 nodes",
                "metadata": {"cluster": "oscar-edinburgh-aks", "region": "uksouth"}
            }),
            normalise_log_entry("azure", {
                "timestamp": "2026-03-31T10:02:00Z",
                "severity": "INFO",
                "source": "nsg/oscar-edinburgh-aks-nsg",
                "message": "NSG rule evaluation: AllowHTTPS matched",
                "metadata": {"nsg": "oscar-edinburgh-aks-nsg"}
            }),
        ]
    return []


def fetch_gcp_logs(dry_run=False, limit=100):
    """Fetch logs from GCP Cloud Logging."""
    if dry_run:
        return [
            normalise_log_entry("gcp", {
                "timestamp": "2026-03-31T10:01:30Z",
                "severity": "INFO",
                "source": "gke/oscar-edinburgh-gke",
                "message": "GKE cluster upgrade available: 1.29 -> 1.30",
                "metadata": {"cluster": "oscar-edinburgh-gke", "region": "europe-west2"}
            }),
            normalise_log_entry("gcp", {
                "timestamp": "2026-03-31T10:03:00Z",
                "severity": "INFO",
                "source": "cloud-nat/oscar-edinburgh-nat",
                "message": "Cloud NAT port allocation: 85% utilised",
                "metadata": {"nat": "oscar-edinburgh-nat"}
            }),
        ]
    return []


def aggregate_logs(providers, dry_run=False, limit=100):
    """Aggregate logs from all specified providers."""
    fetchers = {
        "aws": fetch_aws_logs,
        "azure": fetch_azure_logs,
        "gcp": fetch_gcp_logs,
    }

    if "all" in providers:
        providers = ["aws", "azure", "gcp"]

    all_logs = []
    for provider in providers:
        if provider in fetchers:
            logs = fetchers[provider](dry_run=dry_run, limit=limit)
            all_logs.extend(logs)

    # Sort by timestamp
    all_logs.sort(key=lambda x: x["timestamp"])

    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "dry_run": dry_run,
        "total_entries": len(all_logs),
        "providers": providers,
        "entries": all_logs
    }


def main():
    parser = argparse.ArgumentParser(description="Multi-Cloud Log Aggregator")
    parser.add_argument("--provider", nargs="+", default=["all"],
                        choices=["all", "aws", "azure", "gcp"])
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--limit", type=int, default=100)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--severity", choices=["INFO", "WARNING", "ERROR", "CRITICAL"],
                        help="Filter by severity")

    args = parser.parse_args()

    results = aggregate_logs(args.provider, dry_run=args.dry_run, limit=args.limit)

    if args.severity:
        results["entries"] = [e for e in results["entries"] if e["severity"] == args.severity]
        results["total_entries"] = len(results["entries"])

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print(f"\nMulti-Cloud Log Aggregation Report")
        print(f"{'=' * 50}")
        print(f"Total Entries: {results['total_entries']}")
        print()
        for entry in results["entries"]:
            print(f"  [{entry['provider'].upper()}] [{entry['severity']}] "
                  f"{entry['timestamp']} - {entry['source']}: {entry['message']}")
        print()

    return 0


if __name__ == "__main__":
    sys.exit(main())
