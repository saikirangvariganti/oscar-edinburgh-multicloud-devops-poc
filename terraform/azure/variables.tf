variable "azure_region" {
  description = "Azure region"
  type        = string
  default     = "uksouth"
}

variable "project_name" {
  description = "Project name"
  type        = string
  default     = "oscar-edinburgh"
}

variable "environment" {
  description = "Environment name"
  type        = string
  default     = "dev"
}

variable "vnet_cidr" {
  description = "CIDR block for VNet"
  type        = string
  default     = "10.1.0.0/16"
}

variable "aks_subnet_cidr" {
  description = "CIDR block for AKS subnet"
  type        = string
  default     = "10.1.1.0/24"
}

variable "internal_subnet_cidr" {
  description = "CIDR block for internal subnet"
  type        = string
  default     = "10.1.2.0/24"
}

variable "aks_version" {
  description = "AKS Kubernetes version"
  type        = string
  default     = "1.29"
}

variable "node_count" {
  description = "Default node count"
  type        = number
  default     = 2
}

variable "node_vm_size" {
  description = "VM size for AKS nodes"
  type        = string
  default     = "Standard_D2s_v3"
}

variable "node_min_count" {
  description = "Minimum node count"
  type        = number
  default     = 1
}

variable "node_max_count" {
  description = "Maximum node count"
  type        = number
  default     = 4
}
