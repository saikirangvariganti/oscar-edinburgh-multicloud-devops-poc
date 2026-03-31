"""
Python Scripts Validation Tests
Oscar Edinburgh Multi-Cloud DevOps POC
"""

import os
import sys
import pytest

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS_DIR = os.path.join(BASE_DIR, "scripts")

# Add scripts dir to path for imports
sys.path.insert(0, SCRIPTS_DIR)


class TestScriptFiles:
    """Validate script files exist and are valid Python."""

    def test_health_check_exists(self):
        assert os.path.isfile(os.path.join(SCRIPTS_DIR, "health_check.py"))

    def test_drift_detector_exists(self):
        assert os.path.isfile(os.path.join(SCRIPTS_DIR, "drift_detector.py"))

    def test_log_aggregator_exists(self):
        assert os.path.isfile(os.path.join(SCRIPTS_DIR, "log_aggregator.py"))

    def test_requirements_exists(self):
        assert os.path.isfile(os.path.join(SCRIPTS_DIR, "requirements.txt"))


class TestHealthCheck:
    """Validate health check script functionality."""

    def test_import_health_check(self):
        import health_check
        assert hasattr(health_check, "run_health_checks")

    def test_dry_run_all_providers(self):
        import health_check
        results = health_check.run_health_checks(["all"], dry_run=True)
        assert results["overall"] == "healthy"
        assert results["providers_checked"] == 3

    def test_dry_run_aws_only(self):
        import health_check
        results = health_check.run_health_checks(["aws"], dry_run=True)
        assert results["providers_checked"] == 1
        assert results["results"][0]["provider"] == "aws"

    def test_dry_run_azure_only(self):
        import health_check
        results = health_check.run_health_checks(["azure"], dry_run=True)
        assert results["results"][0]["provider"] == "azure"

    def test_dry_run_gcp_only(self):
        import health_check
        results = health_check.run_health_checks(["gcp"], dry_run=True)
        assert results["results"][0]["provider"] == "gcp"

    def test_health_check_has_timestamp(self):
        import health_check
        results = health_check.run_health_checks(["all"], dry_run=True)
        assert "timestamp" in results

    def test_each_provider_has_checks(self):
        import health_check
        results = health_check.run_health_checks(["all"], dry_run=True)
        for result in results["results"]:
            assert len(result["checks"]) >= 3, \
                f"{result['provider']} has fewer than 3 checks"


class TestDriftDetector:
    """Validate drift detector script functionality."""

    def test_import_drift_detector(self):
        import drift_detector
        assert hasattr(drift_detector, "run_drift_detection")

    def test_validate_terraform_files(self):
        import drift_detector
        result = drift_detector.validate_terraform_files("aws")
        assert result["provider"] == "aws"
        assert result["file_count"] >= 3

    def test_validate_all_providers(self):
        import drift_detector
        for provider in ["aws", "azure", "gcp"]:
            result = drift_detector.validate_terraform_files(provider)
            assert result["status"] in ["valid", "warning"], \
                f"{provider} validation failed: {result.get('message')}"

    def test_dry_run_detection(self):
        import drift_detector
        results = drift_detector.run_drift_detection(dry_run=True)
        assert results["providers_checked"] == 3


class TestLogAggregator:
    """Validate log aggregator script functionality."""

    def test_import_log_aggregator(self):
        import log_aggregator
        assert hasattr(log_aggregator, "aggregate_logs")

    def test_dry_run_aggregation(self):
        import log_aggregator
        results = log_aggregator.aggregate_logs(["all"], dry_run=True)
        assert results["total_entries"] >= 6

    def test_normalised_log_format(self):
        import log_aggregator
        results = log_aggregator.aggregate_logs(["all"], dry_run=True)
        for entry in results["entries"]:
            assert "timestamp" in entry
            assert "provider" in entry
            assert "severity" in entry
            assert "message" in entry

    def test_logs_sorted_by_timestamp(self):
        import log_aggregator
        results = log_aggregator.aggregate_logs(["all"], dry_run=True)
        timestamps = [e["timestamp"] for e in results["entries"]]
        assert timestamps == sorted(timestamps), "Logs not sorted by timestamp"
