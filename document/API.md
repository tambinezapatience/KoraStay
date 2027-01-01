# API Standards and Contracts

## 1. API baseline

The core business API is implemented with Django Ninja. FastAPI exposes the AI service API. Both use versioned, documented contracts and HTTPS in deployed environments.

Exact endpoint schemas are implementation deliverables. This document establishes conventions and expected resource boundaries; it does not claim endpoints already exist.

## 2. API conventions

- Prefix public core endpoints with `/api/v1/`.
- Prefix AI service endpoints with `/ai/v1/` or an equivalent separately versioned service base.
- Use JSON request and response bodies unless a file transfer requires another content type.
- Use standard HTTP methods and status codes.
- Validate all input with explicit schemas.
- Return stable machine-readable error codes and safe human-readable messages.
- Use pagination for collections and bounded filters.
- Use ISO 8601 timestamps with timezone information.
- Represent monetary amounts as decimal strings or a documented exact numeric format, together with currency.
- Use idempotency keys for operations where duplicate submission could cause harm.

## 3. Core resource areas

| Area | Example resource paths (proposed) |
|---|---|
| Identity | `/api/v1/auth/*`, `/api/v1/me` |
| Hotels | `/api/v1/hotels`, `/api/v1/branches` |
| Staff | `/api/v1/employees`, `/api/v1/memberships`, `/api/v1/roles` |
| Rooms | `/api/v1/room-types`, `/api/v1/rooms` |
| Guests | `/api/v1/guests` |
| Reservations | `/api/v1/reservations`, `/api/v1/availability` |
| Front desk | `/api/v1/check-ins`, `/api/v1/check-outs` |
| Finance | `/api/v1/payment-records`, `/api/v1/refunds`, `/api/v1/invoices` |
| Operations | `/api/v1/housekeeping-tasks`, `/api/v1/maintenance-tasks` |
| Reports | `/api/v1/reports/*` |
| Knowledge | `/api/v1/knowledge/documents`, `/api/v1/knowledge/search` |
| Audit | `/api/v1/audit-events` |

These are proposed route names, not an assertion of implemented routes.

## 4. Tenant context

The authenticated identity and verified membership determine the active hotel. A client may select a hotel context only from memberships it is authorized to use. The server must validate that selection on every request. Never trust an LLM-supplied tenant identifier.

Every list, detail, export, nested resource and mutation must apply tenant and branch scope before returning or changing data.

## 5. Error model

Use a consistent response structure, for example:

```json
{
  "error": {
    "code": "RESERVATION_CONFLICT",
    "message": "The requested room is no longer available.",
    "request_id": "correlation-id",
    "details": {}
  }
}
```

Do not expose stack traces, SQL, secrets or cross-tenant record existence. Validation errors should identify safe field-level issues.

## 6. AI service contract

Proposed capabilities:
- Submit a user message with conversation context.
- Retrieve execution status.
- List approval requests visible to the user.
- Approve or reject an eligible action.
- Retrieve authorized conversation history.

The AI service must authenticate requests and preserve user/tenant context across internal calls. It must not accept model-generated claims of authorization.

## 7. Security and reliability

- Enforce authentication and permissions on every protected endpoint.
- Apply rate limits and request size limits.
- Validate content type and file uploads.
- Use CSRF protections where cookie-based authentication applies.
- Apply CORS narrowly.
- Use request IDs and structured audit events.
- Use transactions for multi-record business operations.
- Document retry safety and idempotency behavior.
- Never return another tenant's data, even in error messages or aggregate reports.

## White-label and AI API requirements

Provide tenant-authorized endpoints for reading/updating branding and managing private logo/avatar assets. Only users with the appropriate tenant branding permission may modify settings. Validate asset type, size and dimensions. Branding responses must never include provider secrets.

AI endpoints must resolve active tenant and branch from authenticated verified membership. A client may request a context switch only among authorized memberships and branches. Conversation creation, messages, history, memory, agent runs, approvals and tool results must all be tenant/branch scoped. Switching tenants must not reuse prior tenant conversation or memory.

Support Gemini and Groq through server-side provider adapters and routing policy. Tenants may select only platform-approved model options; they cannot supply API keys, arbitrary endpoints or unapproved models.

## Implemented Phase 1 contracts

- Existing NinjaAPI instance serves `/api/v1/`; hotel and branding routes are registered from `tenants.api`.
- Health routes remain at `/api/v1/health/live` and `/api/v1/health/ready`.
- Validation and unexpected failures return a stable error envelope with `code`, `message`, `request_id`, and `details`.
- Responses include `X-Correlation-ID`; malformed incoming values are replaced with a generated ID.
- FastAPI exposes `/ai/v1/generate` and requires a short-lived signed internal service credential.
- Internal credentials reject missing, expired, wrong-issuer, wrong-audience and invalid-signature tokens. Verified hotel and branch claims must match request context.
