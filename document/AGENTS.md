# Instructions for AI Coding Agents

You are an engineering agent working on Kora Stay. Follow these instructions before inspecting, planning or modifying code.

## 1. Source of truth

Read the relevant documents in `document/` before implementation:
- Product and scope: `PRD.md`, `FEATURES.md`, `PLAN.md`.
- Architecture and data: `ARCHITECTURE.md`, `DATABASE.md`.
- Contracts and security: `API.md`, `AUTHENTICATION.md`, `MCP.md`, `INTEGRATIONS.md`.
- Development and verification: `SETUP.md`, `TESTING.md`, `DEBUG.md`.

If a required document is missing, report it. Do not invent an approved decision.

## 2. Project rules

- Python is the server-side language.
- Django + Django Ninja is the core business platform and source of truth.
- FastAPI is the independently deployable AI service.
- PostgreSQL is the authoritative database.
- Redis remains part of the infrastructure for caching and coordination; Celery handles background jobs.
- Gemini is the primary LLM provider behind a replaceable provider abstraction.
- LangGraph orchestrates supervisor and specialist agents.
- MCP is the controlled tool integration boundary.
- Keep the core a modular monolith unless an approved decision changes this.
- Do not introduce unnecessary frameworks, databases, queues or microservices.

## 3. Security is mandatory

- Treat tenant isolation as a critical invariant.
- Derive tenant context from authenticated membership.
- Never trust tenant IDs from an LLM.
- Enforce permissions in backend services for every request and tool call.
- Use PostgreSQL RLS as defense in depth, not as the only control.
- Never give an LLM direct production database access or unrestricted SQL.
- Validate all external and model-generated input.
- Treat uploaded and retrieved documents as untrusted.
- Keep secrets out of source control, logs, prompts and error messages.
- Minimize personal data sent to external providers.
- Require approval for sensitive or externally visible actions according to policy.

## 4. Implementation workflow

For each task:
1. Restate the requested outcome and scope.
2. Inspect the repository and relevant existing files before editing.
3. Identify assumptions, dependencies and risks.
4. Propose a small implementation plan.
5. Implement only the approved scope.
6. Add or update tests.
7. Run relevant formatters, linters, type checks and tests where available.
8. Report exact commands and actual results.
9. Update documentation when behavior or contracts change.
10. Summarize changed files, limitations and follow-up work.

Do not generate the entire product in one pass. Do not start a later phase before the current phase exit criteria are met.

## 5. Code quality

- Prefer small, cohesive modules and clear boundaries.
- Use type hints and validation schemas.
- Keep business rules out of API handlers and agent prompts.
- Use transactions for multi-record operations.
- Make background jobs idempotent and retry-safe.
- Use explicit timeouts and bounded retries for integrations.
- Add tests for failure paths and authorization boundaries.
- Avoid dead code, speculative abstractions and duplicate implementations.

## 6. Git and repository safety

- Never overwrite or delete user work without inspection and explicit authorization.
- Do not commit secrets, local databases, virtual environments, generated artifacts or real guest data.
- Keep changes focused and use descriptive commit messages.
- Do not force-push or rewrite shared history without explicit approval.
- Do not claim a change is deployed merely because it is committed.

## 7. Reporting

Clearly distinguish:
- Implemented versus planned.
- Tests run versus tests not run.
- Verified behavior versus assumptions.
- Blocking issues versus optional improvements.

Never fabricate test output, API responses, data or successful actions.
