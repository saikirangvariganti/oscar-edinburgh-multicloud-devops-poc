"""
Credential Scanning Tests
Oscar Edinburgh Multi-Cloud DevOps POC

Ensures no secrets, API keys, or credentials are committed.
"""

import os
import re
import pytest

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Patterns that indicate leaked credentials
CREDENTIAL_PATTERNS = [
    (r'AKIA[0-9A-Z]{16}', "AWS Access Key ID"),
    (r'(?i)aws_secret_access_key\s*=\s*["\'][^"\']+["\']', "AWS Secret Key"),
    (r'(?i)password\s*=\s*["\'][^"\']+["\']', "Hardcoded password"),
    (r'(?i)api_key\s*=\s*["\'][^"\']+["\']', "API key"),
    (r'(?i)private_key\s*=\s*["\']-----BEGIN', "Private key"),
    (r'ghp_[a-zA-Z0-9]{36}', "GitHub PAT"),
    (r'sk-[a-zA-Z0-9]{48}', "OpenAI API key"),
]

SCAN_EXTENSIONS = [".py", ".tf", ".yml", ".yaml", ".json", ".sh", ".groovy", "Jenkinsfile", "Dockerfile"]


def get_scannable_files():
    """Get all files that should be scanned for credentials."""
    files = []
    for root, dirs, filenames in os.walk(BASE_DIR):
        # Skip hidden dirs and __pycache__
        dirs[:] = [d for d in dirs if not d.startswith(".") and d != "__pycache__"]
        for filename in filenames:
            if any(filename.endswith(ext) for ext in SCAN_EXTENSIONS) or filename in ["Jenkinsfile", "Dockerfile"]:
                files.append(os.path.join(root, filename))
    return files


class TestCredentialScanning:
    """Scan all files for leaked credentials."""

    @pytest.mark.parametrize("pattern,desc", CREDENTIAL_PATTERNS)
    def test_no_credentials_in_codebase(self, pattern, desc):
        files = get_scannable_files()
        violations = []
        for filepath in files:
            try:
                with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()
                matches = re.findall(pattern, content)
                if matches:
                    rel_path = os.path.relpath(filepath, BASE_DIR)
                    violations.append(f"{rel_path}: {desc} ({len(matches)} match(es))")
            except Exception:
                pass

        assert len(violations) == 0, \
            f"Credential leak detected:\n" + "\n".join(violations)

    def test_no_env_files(self):
        """Ensure no .env files are committed."""
        for root, dirs, files in os.walk(BASE_DIR):
            dirs[:] = [d for d in dirs if not d.startswith(".")]
            for f in files:
                assert f != ".env", f"Found .env file at {os.path.join(root, f)}"

    def test_no_tfstate_files(self):
        """Ensure no Terraform state files are committed."""
        for root, dirs, files in os.walk(BASE_DIR):
            dirs[:] = [d for d in dirs if not d.startswith(".")]
            for f in files:
                assert not f.endswith(".tfstate"), \
                    f"Found tfstate file: {os.path.join(root, f)}"
