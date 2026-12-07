# NGAO Multi-Language Architecture

## Languages & Roles

| Language | Role |
|----------|------|
| **HTML / CSS / JS** | Fast, zero-build frontend & interactive demos (Vercel static) |
| **TypeScript** | Shared types & future API contracts (`src/types.ts`) |
| **Python 3** | Behavioral anomaly engine, exit-risk scoring, batch digests |
| **Bash** | Automation scripts for digests and local tooling |

## Design Principles

- **Cheap**: Static hosting on Vercel Hobby; Python runs offline or on free-tier functions later.
- **Fast**: No heavy frameworks on the critical path. Pages are pure HTML + minimal JS.
- **Accurate**: Scoring logic lives in auditable Python; frontend only displays results.
- **Reliable**: Clear separation — presentation vs. analytics.
- **Harder to abuse**: Hash-chain direction for Digital OB (documented), GFN lockouts, and audit snapshots.

## Key Paths

- `public/` — Deployed frontend
- `analytics/` — Python scoring engines
- `src/` — Shared JS/TS utilities
- `scripts/` — Shell helpers
- `docs/` — Architecture & product notes

## Security Posture (Practical)

No system is “unhackable.” NGAO is designed for:
- Minimal attack surface (static + optional serverless)
- Tamper-evident logging direction (hash chaining)
- Hard compliance gates (GFN / certificate lockouts)
- Clear audit trails for investigators

Production deployments should add authentication, proper secrets management, and a real database before handling live operational data.
