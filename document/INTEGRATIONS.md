# External Integrations

## 1. Integration principles

Integrations must be optional, replaceable where practical, least-privilege and observable. Credentials are stored securely and never exposed to the LLM, client bundles, logs or repository.

## 2. Google Gemini

Gemini is the primary LLM provider. Access it through a provider adapter so model configuration can change without rewriting business workflows.

Requirements:
- Store API credentials in environment/secret management.
- Configure model identifier, timeouts, retry limits and token budgets.
- Validate structured outputs.
- Treat responses as untrusted.
- Minimize and redact personal data before external transmission.
- Track model/provider version and usage metadata without storing unnecessary prompt content.
- Define fallback behavior for timeouts, quota limits and provider outages.
- Never let model output bypass backend authorization.

## 3. LangGraph

Use LangGraph for supervisor and specialist-agent orchestration. Keep state typed and minimal. Persist only what is needed under tenant-aware access rules. Bound recursion, execution time, tool count and token usage. Support cancellation and recoverable execution states.

## 4. Email provider

Email integration uses OAuth with minimum required scopes and secure token storage. Separate mailbox read/search permissions from send permissions. Support draft-first workflows and approval policies. Tokens must be revocable and rotated according to provider capabilities. Email content is untrusted input and may contain prompt injection.

The specific email provider and OAuth application configuration require project-owner approval.

## 5. Object storage

Use private S3-compatible storage for uploaded hotel documents and other approved files. Requirements:
- Private buckets and least-privilege access.
- Short-lived signed access where needed.
- File size/type validation and malware scanning strategy.
- Encryption in transit and at rest.
- Tenant-aware object keys and authorization.
- Retention and deletion lifecycle.
- No public exposure by default.

## 6. Redis and Celery

Redis supports cache, transient coordination and configured Celery broker/result roles. Use namespaced, tenant-aware cache keys. Do not cache authorization decisions beyond safe short-lived boundaries. Avoid sensitive guest data in cache unless justified and protected. Celery tasks must carry explicit, verified tenant context and be idempotent.

## 7. Observability and operations

Record provider, operation, duration, outcome and correlation ID. Redact secrets and sensitive content. Configure bounded retries, timeouts and provider-specific rate limits. Define alerting for repeated failures and quota exhaustion.

## 8. Compliance review

Before production, assess provider data processing terms, data residency, cross-border transfers, applicable Rwanda data-protection obligations, retention and user notices. This document is not legal advice or a compliance certification.

## Groq provider

Support Groq as an additional external AI inference provider alongside Google Gemini. This means Groq, the AI inference provider, not X/Twitter. Implement a dedicated adapter using the same internal provider interface as Gemini. Configure platform-managed API credentials, approved model identifiers, timeouts, bounded retries, rate limits, token/context limits, health checks and usage metadata. Validate structured outputs and treat model output as untrusted. Never expose credentials to tenants, prompts, tools, clients or logs.

## Provider routing and tenant data protection

Gemini and Groq are supported providers. Platform administrators control enabled providers and allowed models. Tenant preferences may select only from this allowlist. Before sending data to either provider, enforce tenant/branch authorization, minimize context and redact unnecessary personal data. Fallback must use an approved provider/model compatible with the task and data classification. Review provider terms, retention, regional processing and cross-border transfer obligations before production. Provider logs must not become a cross-tenant content store.

## Implemented Phase 1 provider and storage boundaries

The FastAPI provider router uses shared `ProviderRequest`, `ProviderResponse`, usage and normalized error contracts. Gemini and Groq SDK adapters are isolated in the AI service. Server configuration allowlists provider names and models; tenants cannot submit provider keys or endpoints.

The private S3 boundary is behind `StorageAdapter`. It supports tenant-prefixed keys, private uploads, metadata, bounded presigned downloads and deletion. `InMemoryStorage` provides deterministic tests. Production credentials and endpoints come from environment variables only.

The AI container is denied Redis and PostgreSQL connectivity by Docker network segmentation and receives only explicitly named provider/internal-auth variables. Provider outages do not make readiness fail unless Django is configured as mandatory.
