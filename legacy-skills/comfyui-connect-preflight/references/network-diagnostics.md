# Network Diagnostics

Run diagnostics only against the exact endpoint already configured or explicitly supplied by the user.

| Check | What it proves | What it does not prove |
|---|---|---|
| DNS lookup | Hostname resolves from Muse runtime | ComfyUI is running |
| TCP connect | Port accepts a connection | API or workflow is usable |
| HTTP response | An HTTP service responds | It is necessarily ComfyUI |
| ComfyUI API metadata | ComfyUI API responds and exposes metadata | Required models/custom nodes are installed |
| Node class check | Required node types are registered | Workflow will render successfully |
| Model metadata check | Required model files appear available | Model is compatible or licensed |

Important:
- `localhost` and `127.0.0.1` refer to the machine running the diagnostic.
- A ComfyUI instance on the user's PC is not automatically visible to a cloud Muse runtime.
- Do not expose a ComfyUI server directly to the public internet without a separately reviewed security design.
- Never disable authentication or TLS validation as a troubleshooting shortcut.
