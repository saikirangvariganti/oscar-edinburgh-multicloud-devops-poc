"""
Monitoring Configuration Validation Tests
Oscar Edinburgh Multi-Cloud DevOps POC
"""

import json
import os
import pytest
import yaml

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MONITORING_DIR = os.path.join(BASE_DIR, "monitoring")


class TestPrometheusConfig:
    """Validate Prometheus configuration."""

    def test_prometheus_config_exists(self):
        path = os.path.join(MONITORING_DIR, "prometheus", "prometheus.yml")
        assert os.path.isfile(path)

    def test_prometheus_config_valid_yaml(self):
        path = os.path.join(MONITORING_DIR, "prometheus", "prometheus.yml")
        with open(path, "r") as f:
            data = yaml.safe_load(f)
        assert data is not None

    def test_prometheus_has_scrape_configs(self):
        path = os.path.join(MONITORING_DIR, "prometheus", "prometheus.yml")
        with open(path, "r") as f:
            data = yaml.safe_load(f)
        assert "scrape_configs" in data
        assert len(data["scrape_configs"]) >= 2

    def test_prometheus_has_rule_files(self):
        path = os.path.join(MONITORING_DIR, "prometheus", "prometheus.yml")
        with open(path, "r") as f:
            data = yaml.safe_load(f)
        assert "rule_files" in data

    def test_alert_rules_exist(self):
        path = os.path.join(MONITORING_DIR, "prometheus", "alert_rules.yml")
        assert os.path.isfile(path)

    def test_alert_rules_valid_yaml(self):
        path = os.path.join(MONITORING_DIR, "prometheus", "alert_rules.yml")
        with open(path, "r") as f:
            data = yaml.safe_load(f)
        assert "groups" in data
        assert len(data["groups"]) >= 2

    def test_alert_rules_have_severity(self):
        path = os.path.join(MONITORING_DIR, "prometheus", "alert_rules.yml")
        with open(path, "r") as f:
            data = yaml.safe_load(f)
        for group in data["groups"]:
            for rule in group["rules"]:
                assert "severity" in rule.get("labels", {}), \
                    f"Alert {rule['alert']} missing severity label"


class TestGrafanaConfig:
    """Validate Grafana configuration."""

    def test_datasource_config_exists(self):
        path = os.path.join(MONITORING_DIR, "grafana", "datasource.yml")
        assert os.path.isfile(path)

    def test_datasource_valid_yaml(self):
        path = os.path.join(MONITORING_DIR, "grafana", "datasource.yml")
        with open(path, "r") as f:
            data = yaml.safe_load(f)
        assert "datasources" in data
        assert len(data["datasources"]) >= 1

    def test_prometheus_datasource_configured(self):
        path = os.path.join(MONITORING_DIR, "grafana", "datasource.yml")
        with open(path, "r") as f:
            data = yaml.safe_load(f)
        names = [ds["name"] for ds in data["datasources"]]
        assert "Prometheus" in names

    def test_dashboard_exists(self):
        path = os.path.join(MONITORING_DIR, "grafana", "dashboard.json")
        assert os.path.isfile(path)

    def test_dashboard_valid_json(self):
        path = os.path.join(MONITORING_DIR, "grafana", "dashboard.json")
        with open(path, "r") as f:
            data = json.load(f)
        assert "dashboard" in data

    def test_dashboard_has_panels(self):
        path = os.path.join(MONITORING_DIR, "grafana", "dashboard.json")
        with open(path, "r") as f:
            data = json.load(f)
        panels = data["dashboard"]["panels"]
        assert len(panels) >= 6, f"Expected at least 6 panels, got {len(panels)}"
