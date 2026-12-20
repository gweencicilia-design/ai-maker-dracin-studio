# Backend Adapter Contract

This skill does not assume a specific provider or API. A backend adapter may be used only after its actual integration is configured and documented.

An adapter should declare:
- backend/provider and adapter version
- model name and immutable revision where available
- supported input types and maximum duration/resolution
- required parameters and documented defaults
- health-check method
- job submission and job-status methods
- output retrieval location
- error mapping and retry policy
- pricing/credit behavior
- license evidence reference

The adapter must:
- never log secrets
- reject missing required inputs
- return a job ID for submitted work
- distinguish queued, running, failed, and completed states
- never report `completed` without an output artifact that can be inspected

Do not invent endpoint URLs, API schemas, model names, or command-line flags. Populate an adapter only from the selected provider's current documentation.
