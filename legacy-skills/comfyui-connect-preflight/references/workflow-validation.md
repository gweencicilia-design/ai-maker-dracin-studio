# Workflow Validation

Before any generation test:
1. Obtain the exact workflow JSON intended for the target ComfyUI API.
2. Identify every node class and required input.
3. Compare node classes with metadata from the connected server.
4. Compare checkpoint, VAE, LoRA, ControlNet, IP-Adapter, and other model references with files actually available on that server.
5. Confirm custom-node dependencies and versions.
6. Validate dimensions, frame count, batch size, and expected resource requirements.
7. Record any unknowns; do not silently substitute models or nodes.

A valid JSON file is not proof that a workflow is executable. A successful queue submission is not proof that rendering completed. Require an output artifact and QC for a successful generation test.
