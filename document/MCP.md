# Model Context Protocol (MCP) Architecture

## 1. Purpose

MCP provides a controlled interface through which AI agents can discover and invoke explicitly registered capabilities. It is not a mechanism for granting the model unrestricted access to hotel systems.

## 2. MCP server domains

### Hotel Operations MCP
Potential tools:
- Search reservations.
- Check room availability.
- Retrieve authorized guest details.
- List arrivals and departures.
- Create or update housekeeping tasks.

### Reporting MCP
Potential tools:
- Generate occupancy reports.
- Generate reservation reports.
- Generate authorized financial and refund reports.
- Export approved reports.

### Knowledge MCP
Potential tools:
- Search hotel policies.
- Retrieve hotel service information.
- Search approved hotel documents with citations.

### Email MCP
Potential tools:
- Search authorized mailboxes.
- Read permitted email threads.
- Search contacts.
- Create drafts.
- Send email only when the user and policy authorize it.

## 3. Tool contract

Every tool must define:
- Stable name and purpose.
- Input schema and validation.
- Output schema and data classification.
- Required permissions.
- Tenant and branch scope.
- Side effects and idempotency behavior.
- Approval requirements.
- Timeout and error behavior.
- Audit event requirements.

## 4. Security requirements

- Authenticate every tool request.
- Propagate verified user identity and tenant context.
- Re-check membership and permissions at execution time.
- Never accept model-supplied tenant context as authoritative.
- Allowlist tools; no arbitrary code, shell or SQL tools.
- Validate and bound every argument.
- Apply rate limits and per-tenant usage controls.
- Redact unnecessary personal data.
- Never expose OAuth tokens or secrets to the model.
- Audit tool invocation, approval, outcome and failure.
- Require approval for sensitive or externally visible operations.
- Protect against prompt injection in tool results and retrieved documents.

## 5. Execution lifecycle

1. Agent proposes a tool call.
2. Orchestrator validates tool name and input schema.
3. Identity and tenant context are verified.
4. Permission and policy checks run.
5. Approval is requested if required.
6. Tool executes through an authorized Django service or approved integration.
7. Result is validated and sensitive fields are minimized.
8. Audit and execution records are persisted.
9. Agent communicates the verified result.

## 6. Error handling

Return structured, bounded errors. Distinguish invalid input, unauthenticated, forbidden, not found, conflict, rate limited, provider unavailable and internal failure. Do not leak another tenant's data or internal secrets through tool errors.

## 7. Testing

Test unauthorized calls, tenant spoofing, permission changes between proposal and execution, malformed arguments, prompt injection, duplicate calls, retries, approval bypass and audit completeness.

## Tenant-specific AI execution and isolation

Every MCP invocation is scoped to the active tenant and authorized branch. Derive user, tenant, branch, role and permission context from authenticated service identity and verified claims. Never accept model-supplied tenant IDs, branch IDs, user IDs or permissions as authoritative.

Tools must never return cross-tenant records, including in aggregates, errors, snippets or identifiers. Knowledge search applies tenant/branch visibility filters before exposing candidate content. Deferred/background executions revalidate membership and permissions. Conversations, memory, tool history, approvals and audit events remain tenant-scoped.

Branding settings are presentation data only and cannot influence authorization or tool availability. Agent workflows must support Gemini and Groq through provider adapters; MCP authorization remains independent of the selected model provider.
