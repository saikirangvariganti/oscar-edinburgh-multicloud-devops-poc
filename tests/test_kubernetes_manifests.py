"""
Kubernetes Manifest Validation Tests
Oscar Edinburgh Multi-Cloud DevOps POC
"""

import os
import pytest
import yaml

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K8S_DIR = os.path.join(BASE_DIR, "kubernetes")


class TestKubernetesManifests:
    """Validate Kubernetes YAML manifests."""

    def test_deployment_exists(self):
        assert os.path.isfile(os.path.join(K8S_DIR, "deployment.yaml"))

    def test_service_exists(self):
        assert os.path.isfile(os.path.join(K8S_DIR, "service.yaml"))

    def test_namespace_exists(self):
        assert os.path.isfile(os.path.join(K8S_DIR, "namespace.yaml"))

    def test_hpa_exists(self):
        assert os.path.isfile(os.path.join(K8S_DIR, "hpa.yaml"))

    def test_deployment_valid_yaml(self):
        with open(os.path.join(K8S_DIR, "deployment.yaml"), "r") as f:
            data = yaml.safe_load(f)
        assert data is not None
        assert data["kind"] == "Deployment"

    def test_deployment_has_resource_limits(self):
        with open(os.path.join(K8S_DIR, "deployment.yaml"), "r") as f:
            data = yaml.safe_load(f)
        container = data["spec"]["template"]["spec"]["containers"][0]
        assert "resources" in container
        assert "limits" in container["resources"]
        assert "requests" in container["resources"]

    def test_deployment_has_health_probes(self):
        with open(os.path.join(K8S_DIR, "deployment.yaml"), "r") as f:
            data = yaml.safe_load(f)
        container = data["spec"]["template"]["spec"]["containers"][0]
        assert "livenessProbe" in container
        assert "readinessProbe" in container

    def test_deployment_runs_as_non_root(self):
        with open(os.path.join(K8S_DIR, "deployment.yaml"), "r") as f:
            data = yaml.safe_load(f)
        security = data["spec"]["template"]["spec"]["securityContext"]
        assert security["runAsNonRoot"] is True

    def test_deployment_has_prometheus_annotations(self):
        with open(os.path.join(K8S_DIR, "deployment.yaml"), "r") as f:
            data = yaml.safe_load(f)
        annotations = data["spec"]["template"]["metadata"]["annotations"]
        assert annotations.get("prometheus.io/scrape") == "true"

    def test_hpa_valid_yaml(self):
        with open(os.path.join(K8S_DIR, "hpa.yaml"), "r") as f:
            data = yaml.safe_load(f)
        assert data["kind"] == "HorizontalPodAutoscaler"
        assert data["spec"]["minReplicas"] >= 1
        assert data["spec"]["maxReplicas"] > data["spec"]["minReplicas"]
