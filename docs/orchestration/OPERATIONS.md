# Orchestration operations

## What is active after these changes are merged

- Pull requests validate `CLOUD-MANIFEST.json`, its generated Markdown view, the control-plane launch stamp, and focused standard-library tests.
- A push to control-plane `main` opens launch-status pull requests against the Hub, Spaceforce Institution, and Meta-Muse, then sends a `repository_dispatch` to the Hub.
- Pushes to the three dependent repositories report their main-branch commit SHA upward in a control-plane Actions run summary. The observation does not alter configuration.
- Hub static delivery uses GitHub Pages. The 39 MB Hub HTML is copied as a static Pages asset, with a small root entry page.
- The Worker serves a read-only health/status API, proxies the configured Pages origin, reads the manifest on requests, and fails closed if the manifest cannot be read.
- Terraform and Kubernetes artifacts are reference scaffolds only. No account resources, stateful services, or clusters are provisioned.

## GitHub setup

Install one GitHub App only on the four fleet repositories. Grant `Contents: write`, `Pull requests: write`, and `Actions: write`. Configure `FLEET_APP_ID` and `FLEET_APP_PRIVATE_KEY` as Actions secrets in the control plane and all three dependent repositories. Do not grant the app a branch-protection bypass; generated launch updates are pull requests.

Enable the Pages source as **GitHub Actions** in the Hub repository settings. Keep the primary branch protected and require review for configuration changes. The owner-only pause/resume workflow verifies `github.actor == Quadrates256`; configure repository rules so the owner-controlled workflow is allowed to update the control-plane branch. If that exception is not configured, the workflow reports the push failure rather than pretending the fleet was paused.

## Cloudflare setup

Cloudflare Workers was approved by the owner on 2026-12-25, superseding the earlier exclusion in the strategy record. The control-plane manifest remains canonical. The Hub workflow deploys only after all of the following are configured in the Hub repository:

- Actions secret `CLOUDFLARE_API_TOKEN`, scoped to deploy the selected Worker.
- Actions variable `CLOUDFLARE_ACCOUNT_ID`.
- Actions variable `CLOUDFLARE_WORKER_CONFIGURED=true`.

The Worker uses the default `workers.dev` endpoint; no custom domain or DNS zone is assumed. The Pages origin is the GitHub Pages URL. A future custom hostname requires an owner-approved DNS and routing change.

## Operations

In the control-plane repository's Actions tab, run **Cloud control plane**:

- `validate` checks the canonical manifest, generated documents, and focused tests.
- `synchronize` opens generated status PRs and dispatches the current manifest to the Hub.
- `pause` or `resume` changes `fleet.mode` as a commit and propagates the mode downward. Only `Quadrates256` is accepted as the actor.

The Hub exposes `GET /api/health` and `GET /api/status`. Device telemetry and radio/TV probing are reported as unconfigured until a fixed, reviewed endpoint allowlist exists. Wallet status remains `prototype-not-connected`; no balances or transaction endpoints exist.

The pause mode publishes a maintenance entry on Pages and makes the Worker return `503` for content requests. The public GitHub Pages origin remains directly addressable; to prevent direct origin access, the owner must also disable Pages in repository settings or move the public entry to an exclusively routed domain. Public source history and already downloaded copies cannot be recalled.

## Future infrastructure

Run Terraform `fmt` and `validate` after installing the CLI and reviewing the Cloudflare provider lock. `enable_managed_resources` defaults to false. Configure remote state and the actual account/domain architecture before adding any resource blocks. No `apply` is automated.

`docs/orchestration/kubernetes.mmd` is a future architecture map, not a cluster specification. Kubernetes, operators, a message broker, and a service mesh remain deferred until a real stateful backend and legal/compliance review exist.
