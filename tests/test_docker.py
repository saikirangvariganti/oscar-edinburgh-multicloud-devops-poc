"""
Docker Configuration Validation Tests
Oscar Edinburgh Multi-Cloud DevOps POC
"""

import os
import pytest

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCKER_DIR = os.path.join(BASE_DIR, "docker")


class TestDockerfiles:
    """Validate Docker configuration."""

    def test_dockerfile_exists(self):
        assert os.path.isfile(os.path.join(DOCKER_DIR, "Dockerfile"))

    def test_dockerignore_exists(self):
        assert os.path.isfile(os.path.join(DOCKER_DIR, ".dockerignore"))

    def test_dockerfile_multistage(self):
        with open(os.path.join(DOCKER_DIR, "Dockerfile"), "r") as f:
            content = f.read()
        from_count = content.lower().count("from ")
        assert from_count >= 2, "Dockerfile should use multi-stage build"

    def test_dockerfile_nonroot_user(self):
        with open(os.path.join(DOCKER_DIR, "Dockerfile"), "r") as f:
            content = f.read()
        assert "USER" in content, "Dockerfile should specify non-root USER"

    def test_dockerfile_healthcheck(self):
        with open(os.path.join(DOCKER_DIR, "Dockerfile"), "r") as f:
            content = f.read()
        assert "HEALTHCHECK" in content, "Dockerfile should have HEALTHCHECK"

    def test_dockerignore_excludes_terraform(self):
        with open(os.path.join(DOCKER_DIR, ".dockerignore"), "r") as f:
            content = f.read()
        assert "terraform" in content.lower(), ".dockerignore should exclude terraform/"

    def test_dockerignore_excludes_git(self):
        with open(os.path.join(DOCKER_DIR, ".dockerignore"), "r") as f:
            content = f.read()
        assert ".git" in content, ".dockerignore should exclude .git"
