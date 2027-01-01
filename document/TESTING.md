# Testing Strategy and Quality Gates

## 1. Testing objectives

Verify functional correctness, tenant isolation, permission enforcement, data integrity, AI safety, integration reliability and operational readiness. Tests must be repeatable and use synthetic data.

## 2. Test layers

### Unit tests
- Domain rules and validation.
- Permission evaluation.
- Reservation state transitions.
- Financial calculations using exact decimal values.
- Agent routing and output validation.
- Tool schemas and policy decisions.

### Integration tests
- Django ORM and PostgreSQL constraints.
- PostgreSQL RLS under the actual application database role.
- Redis and Celery behavior.
- Django Ninja API authentication and authorization.
- FastAPI-to-Django service boundary.
- MCP tool execution and audit records.
- Object storage and provider adapters.

### End-to-end tests
- Tenant onboarding and staff membership.
- Room and reservation lifecycle.
- Check-in and checkout.
- Manual finance record workflows.
- Housekeeping and maintenance.
- Knowledge upload, retrieval and citations.
- AI tool execution with approval and denial paths.

### Security tests
- Cross-tenant read/write attempts.
- Tenant spoofing through headers, payloads, URLs and model arguments.
- Role escalation and branch boundary violations.
- Prompt injection from user input, documents, email and tool results.
- Unrestricted SQL/tool access attempts.
- Secret leakage and sensitive logging.
- Authentication/session abuse and rate limiting.

## 3. AI evaluation

Evaluate:
- Correct agent selection.
- Tool selection and schema compliance.
- Groundedness and citation accuracy.
- Refusal of unauthorized requests.
- Resistance to prompt injection.
- Correct handling of missing or conflicting data.
- Approval enforcement.
- Accurate communication of action outcomes.

Use curated, versioned evaluation cases and synthetic tenant data. Do not evaluate only on subjective conversational quality.

## 4. Quality gates

Before merging:
- Format and lint checks pass.
- Type checks pass where configured.
- Relevant unit and integration tests pass.
- Security-sensitive tests pass.
- Migrations are reviewed.
- Documentation is updated.
- No secrets or real personal data are present.

Before production:
- Full regression suite.
- Tenant-isolation and security assessment.
- Load and performance tests.
- Backup restoration test.
- Monitoring and alert verification.
- AI evaluation and human approval review.

## 5. Test data strategy

Create at least two independent synthetic hotels for isolation tests, with distinct employees, branches, rooms, guests and reservations. Include users with different roles and branch scopes. Ensure test fixtures cannot accidentally share tenant-owned records.

## 6. Reporting results

Report exact commands, environment and pass/fail/skip counts. Distinguish tests actually executed from tests recommended but not run. Never fabricate green test results.

## White-label and AI isolation tests

Use at least two synthetic tenants with distinct branding, branches, users, guest records, knowledge documents, conversations and memory. Verify branding visibility and permission checks; no cross-tenant conversation or memory access; vector retrieval cannot return another tenant's chunks; guest preferences, reports, tools and audit summaries remain scoped; branch-restricted users cannot access other branches; cache keys, Celery tasks and storage preserve scope; tenant switching does not reuse prior context; provider prompts contain only minimum authorized context; and fallback never sends data to an unapproved provider.

## Gemini and Groq provider tests

Test adapters independently for valid and malformed outputs, timeouts, rate limits, quota exhaustion, outages, retry bounds, cancellation, usage metadata, model allowlisting and safe fallback. Verify keys never appear in API responses, logs, prompts or errors. Do not claim live-provider tests passed unless actually run.

## Implemented Phase 1 commands

```bash
cd backend
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py migrate --noinput
pytest -q

cd ../ai_service
pytest -q

cd ..
docker compose config
docker compose up -d db redis api ai worker
```

PostgreSQL integration tests create isolated test state through Django test database conventions. Provider tests mock external SDK behavior and do not require real credentials.

## AI capability evaluation

Maintain synthetic, versioned evaluations for hotel operations answers; room recommendations using real availability; housekeeping prioritization; revenue/occupancy analysis with uncertainty and human authority; tenant-filtered semantic retrieval and citations; audit summaries/reporting with permissions; and tenant-safe automation/refusal of unauthorized requests.
