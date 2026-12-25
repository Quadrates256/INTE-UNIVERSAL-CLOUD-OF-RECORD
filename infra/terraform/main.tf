locals {
  deployment_ready = var.enable_managed_resources && var.cloudflare_account_id != ""
  configuration = {
    worker_name    = var.worker_name
    manifest_url   = var.manifest_url
    static_origins = var.static_origins
  }
}

output "deployment_readiness" {
  description = "Terraform skeleton intentionally provisions no resources until reviewed and explicitly enabled."
  value       = local.deployment_ready ? "enabled-for-reviewed-expansion" : "scaffold-only"
}

output "worker_configuration" {
  value     = local.configuration
  sensitive = false
}

output "configured_origin_regions" {
  description = "Named origin map for a future reviewed multi-region routing module."
  value       = keys(var.static_origins)
}
