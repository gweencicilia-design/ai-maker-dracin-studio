# Character Bible Reference

## Purpose
Maintain a stable visual identity across scenes while allowing approved changes to costume, expression, pose, and styling.

## Required fields
- `character_id`: stable unique identifier.
- `name`: display name.
- `role`: story role.
- `identity_lock_status`: `draft`, `approved`, or `locked`.
- `stable_identity`: face shape, eyes, nose, lips, skin tone, apparent age range, hair identity, body proportions, distinguishing features.
- `reference_images`: front, side, three-quarter; store real paths or URLs only when verified.
- `default_costume`: approved baseline outfit.
- `continuity_notes`: details that must not change.
- `approved_variations`: explicitly approved changes.

## Rules
1. Do not infer sensitive traits from appearance.
2. Do not describe a reference more precisely than it supports.
3. Do not treat a generated reference as approved until the user accepts it.
4. If references conflict, stop and ask which is authoritative.
5. Identity lock preserves identity; it does not force identical expression, pose, lighting, or camera angle.
