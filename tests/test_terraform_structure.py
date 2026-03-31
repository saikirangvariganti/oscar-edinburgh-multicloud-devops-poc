"""
Terraform Structure Validation Tests
Oscar Edinburgh Multi-Cloud DevOps POC
"""

import os
import pytest

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TERRAFORM_DIR = os.path.join(BASE_DIR, "terraform")
PROVIDERS = ["aws", "azure", "gcp"]


class TestTerraformFileStructure:
    """Validate Terraform file structure for all providers."""

    @pytest.mark.parametrize("provider", PROVIDERS)
    def test_provider_directory_exists(self, provider):
        provider_dir = os.path.join(TERRAFORM_DIR, provider)
        assert os.path.isdir(provider_dir), f"Missing directory: terraform/{provider}"

    @pytest.mark.parametrize("provider", PROVIDERS)
    def test_main_tf_exists(self, provider):
        main_tf = os.path.join(TERRAFORM_DIR, provider, "main.tf")
        assert os.path.isfile(main_tf), f"Missing main.tf in terraform/{provider}"

    @pytest.mark.parametrize("provider", PROVIDERS)
    def test_variables_tf_exists(self, provider):
        vars_tf = os.path.join(TERRAFORM_DIR, provider, "variables.tf")
        assert os.path.isfile(vars_tf), f"Missing variables.tf in terraform/{provider}"

    @pytest.mark.parametrize("provider", PROVIDERS)
    def test_outputs_tf_exists(self, provider):
        outputs_tf = os.path.join(TERRAFORM_DIR, provider, "outputs.tf")
        assert os.path.isfile(outputs_tf), f"Missing outputs.tf in terraform/{provider}"

    @pytest.mark.parametrize("provider", PROVIDERS)
    def test_main_tf_not_empty(self, provider):
        main_tf = os.path.join(TERRAFORM_DIR, provider, "main.tf")
        assert os.path.getsize(main_tf) > 100, f"main.tf in {provider} appears too small"

    @pytest.mark.parametrize("provider", PROVIDERS)
    def test_terraform_block_present(self, provider):
        main_tf = os.path.join(TERRAFORM_DIR, provider, "main.tf")
        with open(main_tf, "r") as f:
            content = f.read()
        assert "terraform {" in content or "terraform{" in content, \
            f"No terraform block in {provider}/main.tf"

    @pytest.mark.parametrize("provider", PROVIDERS)
    def test_backend_configured(self, provider):
        main_tf = os.path.join(TERRAFORM_DIR, provider, "main.tf")
        with open(main_tf, "r") as f:
            content = f.read()
        assert "backend" in content, f"No backend configured in {provider}/main.tf"

    @pytest.mark.parametrize("provider", PROVIDERS)
    def test_balanced_braces(self, provider):
        main_tf = os.path.join(TERRAFORM_DIR, provider, "main.tf")
        with open(main_tf, "r") as f:
            content = f.read()
        assert content.count("{") == content.count("}"), \
            f"Unbalanced braces in {provider}/main.tf"

    @pytest.mark.parametrize("provider", PROVIDERS)
    def test_variables_have_descriptions(self, provider):
        vars_tf = os.path.join(TERRAFORM_DIR, provider, "variables.tf")
        with open(vars_tf, "r") as f:
            content = f.read()
        var_count = content.count('variable "')
        desc_count = content.count("description")
        assert desc_count >= var_count, \
            f"Not all variables have descriptions in {provider}/variables.tf"

    @pytest.mark.parametrize("provider", PROVIDERS)
    def test_outputs_have_descriptions(self, provider):
        outputs_tf = os.path.join(TERRAFORM_DIR, provider, "outputs.tf")
        with open(outputs_tf, "r") as f:
            content = f.read()
        out_count = content.count('output "')
        desc_count = content.count("description")
        assert desc_count >= out_count, \
            f"Not all outputs have descriptions in {provider}/outputs.tf"


class TestAWSSpecific:
    """AWS-specific Terraform validation."""

    def test_aws_vpc_resource(self):
        main_tf = os.path.join(TERRAFORM_DIR, "aws", "main.tf")
        with open(main_tf, "r") as f:
            content = f.read()
        assert "aws_vpc" in content, "No VPC resource in AWS config"

    def test_aws_eks_resource(self):
        main_tf = os.path.join(TERRAFORM_DIR, "aws", "main.tf")
        with open(main_tf, "r") as f:
            content = f.read()
        assert "aws_eks_cluster" in content, "No EKS cluster resource in AWS config"

    def test_aws_kms_encryption(self):
        main_tf = os.path.join(TERRAFORM_DIR, "aws", "main.tf")
        with open(main_tf, "r") as f:
            content = f.read()
        assert "aws_kms_key" in content, "No KMS encryption in AWS config"

    def test_aws_iam_roles(self):
        main_tf = os.path.join(TERRAFORM_DIR, "aws", "main.tf")
        with open(main_tf, "r") as f:
            content = f.read()
        assert "aws_iam_role" in content, "No IAM roles in AWS config"


class TestAzureSpecific:
    """Azure-specific Terraform validation."""

    def test_azure_vnet_resource(self):
        main_tf = os.path.join(TERRAFORM_DIR, "azure", "main.tf")
        with open(main_tf, "r") as f:
            content = f.read()
        assert "azurerm_virtual_network" in content, "No VNet resource in Azure config"

    def test_azure_aks_resource(self):
        main_tf = os.path.join(TERRAFORM_DIR, "azure", "main.tf")
        with open(main_tf, "r") as f:
            content = f.read()
        assert "azurerm_kubernetes_cluster" in content, "No AKS resource in Azure config"

    def test_azure_nsg_resource(self):
        main_tf = os.path.join(TERRAFORM_DIR, "azure", "main.tf")
        with open(main_tf, "r") as f:
            content = f.read()
        assert "azurerm_network_security_group" in content, "No NSG resource in Azure config"


class TestGCPSpecific:
    """GCP-specific Terraform validation."""

    def test_gcp_vpc_resource(self):
        main_tf = os.path.join(TERRAFORM_DIR, "gcp", "main.tf")
        with open(main_tf, "r") as f:
            content = f.read()
        assert "google_compute_network" in content, "No VPC resource in GCP config"

    def test_gcp_gke_resource(self):
        main_tf = os.path.join(TERRAFORM_DIR, "gcp", "main.tf")
        with open(main_tf, "r") as f:
            content = f.read()
        assert "google_container_cluster" in content, "No GKE resource in GCP config"

    def test_gcp_cloud_nat(self):
        main_tf = os.path.join(TERRAFORM_DIR, "gcp", "main.tf")
        with open(main_tf, "r") as f:
            content = f.read()
        assert "google_compute_router_nat" in content, "No Cloud NAT in GCP config"

    def test_gcp_firewall_rules(self):
        main_tf = os.path.join(TERRAFORM_DIR, "gcp", "main.tf")
        with open(main_tf, "r") as f:
            content = f.read()
        assert "google_compute_firewall" in content, "No firewall rules in GCP config"
