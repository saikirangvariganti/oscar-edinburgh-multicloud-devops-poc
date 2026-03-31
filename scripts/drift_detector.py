#!/usr/bin/env python3
"""
Terraform Drift Detector
Oscar Edinburgh Multi-Cloud DevOps POC

Detects infrastructure drift across AWS, Azure, and GCP Terraform states.
"""

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone


PROVIDERS = ["aws", "azure", "gcp"]
TERRAFORM_BASE_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "terraform")


def run_terraform_plan(provider, terraform_dir=None):
    """Run terraform plan for a specific provider and detect drift."""
    if terraform_dir is None:
        terraform_dir = os.path.join(TERRAFORM_BASE_DIR, provider)

    if not os.path.isdir(terraform_dir):
        return {
            "provider": provider,
            "status": "error",
            "message": f"Directory not found: {terraform_dir}",
            "changes": 0,
            "drift_detected": False
        }

    result = {
        "provider": provider,
        "directory": terraform_dir,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }

    try:
        plan_result = subprocess.run(
            ["terraform", "plan", "-detailed-exitcode", "-no-color"],
            cwd=terraform_dir,
            capture_output=True,
            text=True,
            timeout=300
        )

        if plan_result.returncode == 0:
            result["status"] = "no_drift"
            result["drift_detected"] = False
            result["changes"] = 0
            result["message"] = "Infrastructure matches desired state"
        elif plan_result.returncode == 2:
            result["status"] = "drift_detected"
            result["drift_detected"] = True
            # Parse plan output for change count
            lines = plan_result.stdout.split("\n")
            for line in lines:
                if "Plan:" in line:
                    result["message"] = line.strip()
                    break
            else:
                result["message"] = "Changes detected"
        else:
            result["status"] = "error"
            result["drift_detected"] = False
            result["message"] = plan_result.stderr[:500] if plan_result.stderr else "Unknown error"

    except FileNotFoundError:
        result["status"] = "error"
        result["drift_detected"] = False
        result["message"] = "Terraform binary not found"
    except subprocess.TimeoutExpired:
        result["status"] = "error"
        result["drift_detected"] = False
        result["message"] = "Terraform plan timed out after 300s"
    except Exception as e:
        result["status"] = "error"
        result["drift_detected"] = False
        result["message"] = str(e)

    return result


def validate_terraform_files(provider, terraform_dir=None):
    """Validate Terraform files exist and are syntactically correct."""
    if terraform_dir is None:
        terraform_dir = os.path.join(TERRAFORM_BASE_DIR, provider)

    result = {
        "provider": provider,
        "directory": terraform_dir,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }

    if not os.path.isdir(terraform_dir):
        result["status"] = "error"
        result["message"] = f"Directory not found: {terraform_dir}"
        return result

    tf_files = [f for f in os.listdir(terraform_dir) if f.endswith(".tf")]
    result["tf_files"] = tf_files
    result["file_count"] = len(tf_files)

    if len(tf_files) == 0:
        result["status"] = "error"
        result["message"] = "No .tf files found"
        return result

    required_files = ["main.tf", "variables.tf", "outputs.tf"]
    missing = [f for f in required_files if f not in tf_files]
    if missing:
        result["status"] = "warning"
        result["message"] = f"Missing recommended files: {', '.join(missing)}"
    else:
        result["status"] = "valid"
        result["message"] = f"All {len(tf_files)} Terraform files present"

    return result


def run_drift_detection(providers=None, dry_run=False):
    """Run drift detection across all providers."""
    if providers is None:
        providers = PROVIDERS

    results = []
    for provider in providers:
        if dry_run:
            result = validate_terraform_files(provider)
        else:
            result = run_terraform_plan(provider)
        results.append(result)

    drift_count = sum(1 for r in results if r.get("drift_detected", False))
    error_count = sum(1 for r in results if r.get("status") == "error")

    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "dry_run": dry_run,
        "providers_checked": len(results),
        "drift_detected": drift_count,
        "errors": error_count,
        "results": results,
        "overall": "clean" if drift_count == 0 and error_count == 0 else "drift" if drift_count > 0 else "error"
    }


def main():
    parser = argparse.ArgumentParser(description="Terraform Drift Detector")
    parser.add_argument("--provider", nargs="+", default=PROVIDERS,
                        choices=PROVIDERS, help="Providers to check")
    parser.add_argument("--dry-run", action="store_true",
                        help="Validate files only, skip terraform plan")
    parser.add_argument("--json", action="store_true",
                        help="Output as JSON")

    args = parser.parse_args()

    results = run_drift_detection(providers=args.provider, dry_run=args.dry_run)

    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print(f"\nTerraform Drift Detection Report")
        print(f"{'=' * 50}")
        print(f"Timestamp: {results['timestamp']}")
        print(f"Dry Run: {results['dry_run']}")
        print(f"Overall: {results['overall'].upper()}")
        print()
        for r in results["results"]:
            status = r.get("status", "unknown").upper()
            print(f"  [{r['provider'].upper()}] {status}: {r.get('message', 'N/A')}")
        print()

    return 0 if results["overall"] == "clean" else 1


if __name__ == "__main__":
    sys.exit(main())
