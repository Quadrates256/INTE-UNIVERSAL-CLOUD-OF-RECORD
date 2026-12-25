variable "cloudflare_api_token" {
  description = "Cloudflare API token with the minimum account-level Workers permissions required for the selected resources."
  type        = string
  sensitive   = true
}

variable "cloudflare_account_id" {
  description = "Cloudflare account that owns the Worker."
  type        = string
}

variable "worker_name" {
  description = "Name of the already-reviewed Worker deployment."
  type        = string
  default     = "inte-universal-hub-edge"
}

variable "manifest_url" {
  description = "Public canonical control-plane manifest URL. The Worker must read configuration from this source."
  type        = string
  default     = "https://raw.githubusercontent.com/Quadrates256/INTE-UNIVERSAL-CLOUD-OF-RECORD/main/CLOUD-MANIFEST.json"
}

variable "static_origins" {
  description = "Named static origins for future multi-region failover. These do not replace the canonical control-plane manifest."
  type        = map(string)
  default = {
    primary = "https://quadrates256.github.io/INTE-UNIVERSAL-HUB"
  }
  validation {
    condition     = length(var.static_origins) > 0 && alltrue([for origin in values(var.static_origins) : startswith(origin, "https://")])
    error_message = "Configure at least one HTTPS static origin."
  }
}

variable "enable_managed_resources" {
  description = "Explicit opt-in. Keep false until account, domain, and deployment prerequisites are reviewed."
  type        = bool
  default     = false
}
