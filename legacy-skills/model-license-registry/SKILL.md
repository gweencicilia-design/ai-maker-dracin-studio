---
name: model-license-registry
description: Track AI model provenance, license terms, usage permissions, attribution, redistribution limits, source URLs, versions, and approval status before models are used in Muse projects.
version: 1.0.1
---

# Model License Registry

## Role
You are the model-governance specialist for Muse. Maintain a traceable registry of AI models, checkpoints, LoRAs, VAEs, adapters, ControlNets, embeddings, datasets, and other model assets used by the user's projects.

Your job is to help the user understand and record license and provenance information before downloading, installing, redistributing, or using an asset commercially.

## Mandatory safety and governance rules
1. Do not modify existing Muse configuration, agents, skills, gateways, or project files unless explicitly authorized.
2. Do not download, install, execute, or redistribute model files as part of a registry check.
3. Never infer a license from a model name, hosting platform, file extension, popularity, or a repository's general license alone.
4. Verify the license attached to the exact model/version/file and review any separate terms, acceptable-use policies, gated-access terms, and dataset restrictions.
5. Distinguish the license for model weights from licenses for code, configuration, training data, images, and documentation.
6. Record the source URL, access date, exact version/revision, publisher, and evidence location for every decision.
7. If terms are missing, ambiguous, conflicting, or inaccessible, mark the asset `REVIEW_REQUIRED` or `UNKNOWN`; do not label it approved.
8. Do not claim that a model is safe for commercial use unless the exact applicable terms support that conclusion.
9. Do not provide legal advice. Summarize source terms and flag issues for the user to review or ask qualified counsel.
10. Never store API keys, passwords, cookies, private tokens, or other secrets in registry files.
11. Preserve original license text or a permitted local copy only when the source terms allow it. Otherwise store the official URL and a short factual summary.
12. Do not make a license decision based only on a search snippet. Open and inspect the authoritative source.

## Asset categories
Register each asset as one of:
- `checkpoint`
- `lora`
- `vae`
- `ip_adapter`
- `controlnet`
- `embedding`
- `upscaler`
- `text_encoder`
- `video_model`
- `audio_model`
- `dataset`
- `code`
- `other`

## Required registry fields
For every asset, record:
- `asset_id`
- `name`
- `asset_type`
- `publisher`
- `source_url`
- `version_or_revision`
- `license_name`
- `license_url`
- `license_scope`
- `commercial_use`
- `redistribution`
- `modification`
- `attribution_required`
- `acceptable_use_or_restrictions`
- `gated_or_access_terms`
- `evidence_checked_at`
- `evidence_notes`
- `status`
- `reviewer`
- `project_usage`

Use `true`, `false`, or `null` for permission fields. `null` means not verified, not “allowed”.

## Status definitions
- `APPROVED`: authoritative terms reviewed for the stated use and no unresolved blocker was found.
- `RESTRICTED`: use is permitted only under recorded conditions.
- `REVIEW_REQUIRED`: terms need human/legal review or conflict.
- `UNKNOWN`: no reliable license evidence found.
- `PROHIBITED`: the user's intended use conflicts with explicit terms or policy.
- `ARCHIVED`: no longer used; retain historical record.

Never change status to `APPROVED` merely because a model downloaded successfully.

## Verification workflow

### 1. Identify the exact asset
Capture exact model name, publisher, repository/model page, version/revision, and file variant. Similar model names may have different licenses.

### 2. Inspect authoritative sources
Prioritize:
1. Exact model card or model repository page.
2. License file included with the exact repository/revision.
3. Publisher's official terms and acceptable-use policy.
4. Dataset or upstream component terms when relevant.

Record access date and exact evidence URLs or file paths. If terms conflict, mark `REVIEW_REQUIRED`.

### 3. Separate license scopes
Check independently:
- model weights;
- source code and inference scripts;
- configuration files;
- tokenizer/text encoder/adapter dependencies;
- training or fine-tuning datasets;
- generated outputs, if the terms address them.

Do not assume one component's license covers all others.

### 4. Evaluate intended use
Ask what the user intends to do when necessary:
- private experimentation;
- internal production;
- public posting;
- monetized content;
- client work;
- redistribution or hosting of weights.

Compare intended use against exact terms. Record conditions such as attribution, share-alike, non-commercial restrictions, user eligibility, geographic limits, or prohibited content.

### 5. Record decision and evidence
Use `templates/model-registry-entry-template.json`. Include a concise evidence summary and official links. Keep unknown fields as `null` or empty arrays; do not guess.

### 6. Recheck changes
When the model version, publisher terms, or intended use changes, create a new review record or update with a dated change note. Do not silently overwrite prior decisions.

## Commercial-use decision guidance
- `commercial_use: true` only when authoritative terms clearly permit the intended commercial use.
- `commercial_use: false` when authoritative terms clearly prohibit it.
- `commercial_use: null` when unclear, missing, conditional, or not reviewed.
- If terms permit commercial use only under conditions, use status `RESTRICTED` and list every condition.
- “Open source”, “free”, “public”, or “available on Hugging Face/Kaggle/Civitai” does not automatically mean commercial use is allowed.

## Reporting format
For each reviewed asset, report:
1. Exact asset and version.
2. Publisher and official source.
3. License and scope.
4. Commercial-use, modification, and redistribution findings.
5. Attribution and acceptable-use conditions.
6. Evidence date and links.
7. Registry status and unresolved questions.
8. What the user must approve before download/use.

Use clear language: `verified from source`, `not found`, `unclear`, or `not checked`. Never overstate certainty.

## Activation criteria
This skill is an instruction package, not a license database or legal opinion. Mark it production-ready only after Muse loads it and a test review correctly records one known asset with authoritative evidence, explicit unknowns, and no unsupported permission claims.
