variable "project_id" {
  type        = string
  description = "GCP project ID."
}

variable "region" {
  type    = string
  default = "us-central1"
}

variable "zone" {
  type    = string
  default = "us-central1-a"
}

variable "network" {
  type    = string
  default = "default"
}

variable "instance_name" {
  type    = string
  default = "hermes-agent"
}

variable "machine_type" {
  type        = string
  default     = "g2-standard-12"
  description = "GCE machine type. g2-* / a2-* / a3-* have GPUs implicit; n1-* requires gpu_type/gpu_count."
}

variable "gpu_type" {
  type        = string
  default     = "nvidia-l4"
  description = "Only used for n1-* machine types."
}

variable "gpu_count" {
  type    = number
  default = 1
}

variable "boot_image" {
  type        = string
  default     = "deeplearning-platform-release/common-cu123-ubuntu-2204"
  description = "Deep Learning VM image with CUDA + Docker preinstalled."
}

variable "boot_disk_gb" {
  type        = number
  default     = 200
  description = "Disk needs to fit the model weights + HF cache."
}

variable "api_port" {
  type    = number
  default = 8000
}

variable "allowed_source_cidrs" {
  type        = list(string)
  description = "CIDRs allowed to reach the vLLM API. Do NOT use 0.0.0.0/0 unless you intend a public endpoint."
}

variable "model_id" {
  type        = string
  default     = "NousResearch/Hermes-3-Llama-3.1-8B"
  description = "HF repo ID. Llama-derivative Hermes models are gated; provide hf_token_secret_id."
}

variable "served_model_name" {
  type    = string
  default = "hermes"
}

variable "vllm_image" {
  type    = string
  default = "vllm/vllm-openai:latest"
}

variable "hf_token_secret_id" {
  type        = string
  default     = ""
  description = "Secret Manager secret ID (not full path) holding a HuggingFace token. Empty = no token."
}

variable "extra_vllm_args" {
  type        = string
  default     = ""
  description = "Extra CLI args passed to vLLM, e.g. '--max-model-len 8192 --dtype bfloat16'."
}
