terraform {
  required_version = ">= 1.5"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
  zone    = var.zone
}

locals {
  # GPU is implicit in g2/a2/a3 machine families; explicit guest_accelerator
  # is only valid (and required) for n1 + attached GPUs.
  needs_explicit_accelerator = !(
    startswith(var.machine_type, "g2-") ||
    startswith(var.machine_type, "a2-") ||
    startswith(var.machine_type, "a3-")
  )
}

resource "google_service_account" "hermes" {
  account_id   = "${var.instance_name}-sa"
  display_name = "Hermes Agent VM"
}

resource "google_project_iam_member" "secret_accessor" {
  count   = var.hf_token_secret_id == "" ? 0 : 1
  project = var.project_id
  role    = "roles/secretmanager.secretAccessor"
  member  = "serviceAccount:${google_service_account.hermes.email}"
}

resource "google_project_iam_member" "log_writer" {
  project = var.project_id
  role    = "roles/logging.logWriter"
  member  = "serviceAccount:${google_service_account.hermes.email}"
}

resource "google_compute_firewall" "hermes_api" {
  name    = "${var.instance_name}-api"
  network = var.network

  allow {
    protocol = "tcp"
    ports    = [tostring(var.api_port)]
  }

  source_ranges = var.allowed_source_cidrs
  target_tags   = [var.instance_name]
}

resource "google_compute_instance" "hermes" {
  name         = var.instance_name
  machine_type = var.machine_type
  zone         = var.zone
  tags         = [var.instance_name]

  boot_disk {
    initialize_params {
      image = var.boot_image
      size  = var.boot_disk_gb
      type  = "pd-balanced"
    }
  }

  dynamic "guest_accelerator" {
    for_each = local.needs_explicit_accelerator && var.gpu_count > 0 ? [1] : []
    content {
      type  = var.gpu_type
      count = var.gpu_count
    }
  }

  scheduling {
    on_host_maintenance = "TERMINATE"
    automatic_restart   = true
    preemptible         = false
  }

  network_interface {
    network = var.network
    access_config {}
  }

  service_account {
    email  = google_service_account.hermes.email
    scopes = ["cloud-platform"]
  }

  metadata = {
    install-nvidia-driver = "True"
    enable-oslogin        = "TRUE"
  }

  metadata_startup_script = templatefile("${path.module}/startup.sh", {
    model_id           = var.model_id
    served_model_name  = var.served_model_name
    api_port           = var.api_port
    vllm_image         = var.vllm_image
    hf_token_secret_id = var.hf_token_secret_id
    extra_vllm_args    = var.extra_vllm_args
  })

  allow_stopping_for_update = true
}
