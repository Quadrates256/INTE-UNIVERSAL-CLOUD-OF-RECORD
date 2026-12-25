# Terraform edge skeleton

This directory is intentionally a **scaffold**, not a deployable infrastructure module. It adds no Cloudflare resources. The named `static_origins` map records the future multi-region shape; the current Worker uses only the primary origin. The provider is pinned to the v5 major line; resource definitions should be added only after the actual Cloudflare account, hostname, access policy, and state backend are approved.

Run `terraform fmt` and `terraform validate` after Terraform is installed. `enable_managed_resources` defaults to `false`; do not store API tokens in `*.tfvars`, state files, or Git. Supply the sensitive token through `TF_VAR_cloudflare_api_token` in a protected environment. Keep state in a reviewed remote backend before creating resources. No `terraform apply` is part of the GitHub workflow.

The canonical manifest URL is public and can be overridden only through a reviewed manifest change. Do not copy fleet configuration into Terraform variables.
