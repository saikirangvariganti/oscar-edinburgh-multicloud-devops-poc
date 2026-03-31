variable "gcp_project_id" {
  description = "GCP project ID"
  type        = string
  default     = "oscar-edinburgh-poc"
}

variable "gcp_region" {
  description = "GCP region"
  type        = string
  default     = "europe-west2"
}

variable "project_name" {
  description = "Project name"
  type        = string
  default     = "oscar-edinburgh"
}

variable "gke_subnet_cidr" {
  description = "CIDR for GKE subnet"
  type        = string
  default     = "10.2.1.0/24"
}

variable "internal_subnet_cidr" {
  description = "CIDR for internal subnet"
  type        = string
  default     = "10.2.2.0/24"
}

variable "pods_cidr" {
  description = "Secondary CIDR for pods"
  type        = string
  default     = "10.3.0.0/16"
}

variable "services_cidr" {
  description = "Secondary CIDR for services"
  type        = string
  default     = "10.4.0.0/16"
}

variable "master_cidr" {
  description = "CIDR for GKE master"
  type        = string
  default     = "172.16.0.0/28"
}

variable "node_count" {
  description = "Default node count"
  type        = number
  default     = 2
}

variable "node_machine_type" {
  description = "GKE node machine type"
  type        = string
  default     = "e2-medium"
}

variable "node_min_count" {
  description = "Min node count"
  type        = number
  default     = 1
}

variable "node_max_count" {
  description = "Max node count"
  type        = number
  default     = 4
}
