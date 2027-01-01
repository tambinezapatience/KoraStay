# Development Setup

## 1. Status

This guide describes the intended development environment. Exact dependency versions, commands and service names must be finalized when Phase 1 implementation is created. Do not assume the application is already implemented.

Phase 1 adds real Hotel and branding models, signed AI-service authentication, provider adapters and tenant storage boundaries. Live Gemini/Groq credentials remain optional for local tests.

## 2. Prerequisites

Install and verify:
- Git.
- A supported Python 3 version selected and pinned during Phase 1.
- Docker Engine and Docker Compose plugin.
- A code editor with Python support.
- Access to the Kora Stay GitHub repository.

Optional tools such as PostgreSQL clients and API clients may be used for development.

## 3. Clone the repository

```bash
git clone https://github.com/tambinezapatience/KoraStay.git
cd KoraStay
```

## 4. Expected setup sequence

Once Phase 1 source files exist:
1. Copy the documented environment template to a local environment file.
2. Set local-only development values. Never use production secrets.
3. Build and start services using the committed Docker Compose configuration.
4. Apply Django migrations.
5. Create a local development administrator using the documented command.
6. Run the automated test suite.
7. Verify core and AI service health endpoints.
8. Review logs for startup or dependency errors.

The exact commands must be added alongside the Phase 1 implementation; this document intentionally does not invent service names or commands before those files exist.

## 5. Environment configuration

Expected configuration categories:
- Django secret key and debug/allowed-host settings.
- Database URL and credentials.
- Redis URL.
- AI service URL and internal authentication.
- Gemini API key and model identifier.
- Object storage endpoint, bucket and credentials.
- Email OAuth configuration when implemented.
- Logging and telemetry settings.

Maintain a committed `.env.example` containing placeholders only. Keep real `.env` files out of Git. Validate required configuration at startup and fail safely when missing.

## 6. Local data and safety

Use synthetic hotel, employee and guest data only. Do not import production personal data into local development. Do not commit database volumes, uploaded documents, credentials, tokens, dumps or logs.

## 7. Troubleshooting

Use [DEBUG.md](DEBUG.md) for systematic investigation. Record the exact command, environment, error and reproduction steps. Never paste secrets or real guest information into issue reports.

## Additional AI provider configuration

The environment must support both Gemini and Groq using platform-managed secrets and placeholders only in the environment template. Suggested variables include GEMINI_API_KEY, GEMINI_DEFAULT_MODEL, GROQ_API_KEY and GROQ_DEFAULT_MODEL, plus server-side provider allowlist/routing configuration. Final names and model identifiers must match the implemented SDK versions. Never commit real credentials or expose provider keys to tenant administrators or frontend applications.

## Tenant branding and AI development fixtures

Store tenant branding assets in private S3-compatible storage with tenant-authorized access. Local fixtures should create at least two synthetic tenants with distinct branding, branches, users and AI contexts to verify isolation. Never use real guest data or real tenant documents in local fixtures.
