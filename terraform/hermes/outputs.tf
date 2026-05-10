output "instance_name" {
  value = google_compute_instance.hermes.name
}

output "instance_external_ip" {
  value = google_compute_instance.hermes.network_interface[0].access_config[0].nat_ip
}

output "api_url" {
  value = "http://${google_compute_instance.hermes.network_interface[0].access_config[0].nat_ip}:${var.api_port}/v1"
}

output "service_account_email" {
  value = google_service_account.hermes.email
}
