# Lip-Sync Backend Preflight

Run these checks read-only before any generation:

1. **Skill visibility** — Muse can locate this `SKILL.md` and its references.
2. **Backend configured** — identify provider/backend and documented endpoint or local service.
3. **Reachability** — use only the provider's documented health/status check.
4. **Authentication** — confirm connection state without exposing secrets.
5. **Model availability** — exact model name, revision, runtime requirements, and download state.
6. **License** — matching model/revision entry exists in the model license registry and is approved for the intended use.
7. **Input readiness** — image/video and audio paths are readable by the execution environment.
8. **Output readiness** — destination exists and has sufficient space.
9. **Cost gate** — estimate cost; stop for explicit approval if paid credits or cloud compute are involved.

Report each item as `PASS`, `FAIL`, `UNKNOWN`, or `NOT_CHECKED`, with evidence. `UNKNOWN` is not a pass.
