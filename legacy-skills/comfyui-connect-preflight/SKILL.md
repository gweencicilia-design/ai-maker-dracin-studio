---
name: comfyui-connect-preflight
version: 1.0.1
description: Read-only preflight checks for a ComfyUI connection used by Muse. Detect configuration and connectivity issues without changing the existing Muse system.
---

# ComfyUI Connect Preflight

## Purpose
Audit whether Muse can reach an intended ComfyUI server and whether that server is ready for a controlled test. This skill performs diagnostics and reporting; it does not install, start, reconfigure, or repair ComfyUI.

## Mandatory boundaries
- Start in read-only mode.
- Do not modify Muse agents, gateway, existing skills, workflows, configuration, chat history, or project files.
- Do not install dependencies, download models, start/stop services, open firewall ports, change endpoints, or create cloud resources without explicit user approval.
- Never request or print passwords, API keys, cookies, bearer tokens, or other secrets.
- Do not assume `localhost` on Muse's server refers to the user's PC. `localhost` always means the machine/container where the check runs.
- Do not claim the user's PC or GPU is reachable unless a test from the actual Muse execution environment proves it.
- Do not mark a connection `ACTIVE` based only on a configured URL or a successful DNS lookup.
- Preserve all existing settings. Report proposed changes separately and wait for approval.

## Inputs to identify
1. Where Muse runs: local PC, VPS, container, or managed cloud.
2. Where ComfyUI runs: same host, another host, or cloud service.
3. Configured base URL/host and port, with secrets redacted.
4. Whether HTTPS, reverse proxy, VPN, or tunnel is involved.
5. Expected ComfyUI version and required custom nodes.
6. Intended workflow and required checkpoint/VAE/LoRA/IP-Adapter files.

If location or endpoint is unknown, report `UNKNOWN`; do not guess.

## Preflight sequence
### 1. Configuration inspection
- Read only the approved connection configuration.
- Record endpoint host, scheme, and port; redact credentials and URL query secrets.
- Check whether the endpoint is `localhost`/`127.0.0.1`; explain that this points to the Muse runtime if the check runs there.
- Do not expose private network details in public logs.

### 2. Network and service checks
Use only approved, non-mutating checks from the Muse execution environment:
- DNS resolution, if a hostname is used.
- TCP connection to the configured host and port.
- HTTP(S) health/root endpoint only if supported by the deployed ComfyUI setup.
- WebSocket availability only if required by the actual integration and documented.
- TLS certificate validity for HTTPS.

Do not scan unrelated ports, enumerate networks, bypass authentication, or probe hosts not explicitly configured by the user.

### 3. ComfyUI readiness
If the service is reachable and authorized:
- Read version/build information if exposed safely.
- Check required API routes using documented, non-mutating methods.
- Check whether the integration can retrieve the object info / available node metadata if supported.
- Confirm required custom node classes exist.
- Check required model files by metadata/listing only where access is authorized; do not download them.
- Distinguish service reachability from workflow readiness.

### 4. Workflow compatibility
- Validate the intended workflow JSON against the actual ComfyUI API format and installed node classes.
- Check referenced model names and node types against observed server metadata.
- Do not invent node names, model paths, or workflow schemas.
- Do not queue a generation job during preflight.

### 5. Report and decision
Create a report using `templates/preflight-report.json`.
Statuses:
- `CONNECTED_READY`: service reachable and all required workflow dependencies verified.
- `CONNECTED_NOT_READY`: service reachable but one or more required dependencies/workflow checks fail.
- `UNREACHABLE`: configured service could not be reached from the Muse runtime.
- `CONFIG_MISSING`: no approved endpoint/configuration is available.
- `UNKNOWN`: insufficient evidence or permissions.

Only a separate user-approved generation test can establish that an actual render works. Do not promote an agent or skill to Active from preflight alone.

## Safe repair recommendations
For each failure, provide:
- observed evidence and timestamp
- likely cause, clearly labeled as hypothesis
- lowest-risk next step
- whether the step changes configuration, installs software, incurs cost, or requires user action

Wait for explicit approval before executing any change.
