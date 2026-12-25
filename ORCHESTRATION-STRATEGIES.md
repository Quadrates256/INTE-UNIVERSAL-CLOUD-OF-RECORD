# INTE Orchestration Strategies

`CLOUD-MANIFEST.json` is the machine-readable source of truth. `CLOUD-MANIFEST.md` is generated from it and checked in CI. Fleet configuration changes land as reviewed commits on `main`; platform status reports are separate observations and never become configuration authority.

## Current strategy

| Strategy | Decision |
|---|---|
| GitOps | Active: validate the manifest, generate launch status, and dispatch Hub configuration updates from this control plane. |
| Infrastructure as Code | Terraform skeleton included for a future Cloudflare edge deployment; no resources are created until variables are configured and an operator runs `apply`. |
| Kubernetes + Operators | Deferred until real stateful services exist. A reference topology is in `docs/orchestration/kubernetes.mmd`; it is not a deployment manifest. |
| Serverless / Edge | Cloudflare Workers is approved by the owner on 2026-12-25, superseding the prior exclusion. The Worker reads configuration from the control-plane manifest. |
| Multi-cloud / Hybrid | Future option; not implemented until a second provider is selected and tested. |
| Event-driven | GitHub `repository_dispatch` carries repository change reports and downward configuration notifications. |
| Service mesh | Deferred until there are multiple independently operated backend services. |

## Phased path

1. **GitOps now:** validate the canonical manifest on pull requests and pushes; generate launch status from it; allow an owner-only pause/resume dispatch; report dependent-repository commits upward.
2. **Static + edge:** publish the Hub through GitHub Pages and deploy the Worker only after repository Pages settings and Cloudflare credentials are configured.
3. **Infrastructure as Code:** review and apply the Terraform scaffold manually after Cloudflare account/zone details and state storage are approved.
4. **Stateful services:** consider Kubernetes and event infrastructure only after legal/compliance review and a concrete backend requirement.

## Operational guardrails

- The control-plane manifest is the only configuration authority. Generated status and telemetry reports are observations, not configuration.
- Changes to `main` are reviewed. The owner-only pause/resume workflow verifies the GitHub actor before changing fleet mode.
- GitHub App credentials and Cloudflare tokens are repository secrets; never commit them.
- Static Hub content remains available without the status API. The edge Worker is not the source of truth.
- Device, stream, and wallet-node status stays `not-configured` or `prototype-not-connected` until real, explicitly allowlisted probes are added.
- Financial and wallet language remains designation/prototype/sandbox only. No financial rails are provisioned by these templates.
- Pausing the managed Pages/Worker delivery does not erase public Git history or guarantee removal of copies already cached or downloaded.

## Prerequisites before enabling automation

Configure `FLEET_APP_ID` and `FLEET_APP_PRIVATE_KEY` as Actions secrets in this repository and each dependent repository. Install the app only on the four fleet repositories, with `contents: write`, `pull requests: write`, and `actions: write`. Keep branch protection enabled; generated launch-status changes are pull requests and are never auto-merged. Configure `CLOUDFLARE_API_TOKEN` only in the Hub repository when ready to deploy the Worker.

Powered by OBSOFTWARE™ · Independent Owner & Chief Architect
