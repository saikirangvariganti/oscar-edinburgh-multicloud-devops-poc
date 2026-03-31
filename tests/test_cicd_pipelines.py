"""
CI/CD Pipeline Validation Tests
Oscar Edinburgh Multi-Cloud DevOps POC
"""

import os
import pytest
import yaml

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestJenkinsPipeline:
    """Validate Jenkinsfile structure."""

    def test_jenkinsfile_exists(self):
        path = os.path.join(BASE_DIR, "cicd", "jenkins", "Jenkinsfile")
        assert os.path.isfile(path), "Jenkinsfile not found"

    def test_jenkinsfile_has_pipeline_block(self):
        path = os.path.join(BASE_DIR, "cicd", "jenkins", "Jenkinsfile")
        with open(path, "r") as f:
            content = f.read()
        assert "pipeline {" in content or "pipeline{" in content, "No pipeline block"

    def test_jenkinsfile_has_stages(self):
        path = os.path.join(BASE_DIR, "cicd", "jenkins", "Jenkinsfile")
        with open(path, "r") as f:
            content = f.read()
        assert "stages {" in content or "stages{" in content, "No stages block"

    def test_jenkinsfile_has_test_stage(self):
        path = os.path.join(BASE_DIR, "cicd", "jenkins", "Jenkinsfile")
        with open(path, "r") as f:
            content = f.read()
        assert "Test" in content, "No Test stage in Jenkinsfile"

    def test_jenkinsfile_has_security_scan(self):
        path = os.path.join(BASE_DIR, "cicd", "jenkins", "Jenkinsfile")
        with open(path, "r") as f:
            content = f.read()
        assert "Security" in content or "security" in content or "tfsec" in content or "trivy" in content, \
            "No security scanning in Jenkinsfile"

    def test_jenkinsfile_has_deploy_stage(self):
        path = os.path.join(BASE_DIR, "cicd", "jenkins", "Jenkinsfile")
        with open(path, "r") as f:
            content = f.read()
        assert "Deploy" in content, "No Deploy stage in Jenkinsfile"


class TestGitHubActionsWorkflow:
    """Validate GitHub Actions workflow."""

    def test_workflow_file_exists(self):
        path = os.path.join(BASE_DIR, "cicd", "github-actions", "ci-cd.yml")
        assert os.path.isfile(path), "GitHub Actions workflow not found"

    def test_workflow_valid_yaml(self):
        path = os.path.join(BASE_DIR, "cicd", "github-actions", "ci-cd.yml")
        with open(path, "r") as f:
            data = yaml.safe_load(f)
        assert data is not None, "Workflow YAML is empty"

    def test_workflow_has_jobs(self):
        path = os.path.join(BASE_DIR, "cicd", "github-actions", "ci-cd.yml")
        with open(path, "r") as f:
            data = yaml.safe_load(f)
        assert "jobs" in data, "No jobs in workflow"

    def test_workflow_has_validate_job(self):
        path = os.path.join(BASE_DIR, "cicd", "github-actions", "ci-cd.yml")
        with open(path, "r") as f:
            data = yaml.safe_load(f)
        assert "validate" in data["jobs"], "No validate job"

    def test_workflow_has_test_job(self):
        path = os.path.join(BASE_DIR, "cicd", "github-actions", "ci-cd.yml")
        with open(path, "r") as f:
            data = yaml.safe_load(f)
        assert "test" in data["jobs"], "No test job"

    def test_workflow_triggers_on_push(self):
        path = os.path.join(BASE_DIR, "cicd", "github-actions", "ci-cd.yml")
        with open(path, "r") as f:
            data = yaml.safe_load(f)
        assert "push" in data.get("on", data.get(True, {})), "No push trigger"
