# Authentication, Authorization and Tenant Access

## 1. Security objectives

Only verified users may access Kora Stay. Every request must be scoped to an authorized hotel membership and the permissions relevant to the requested action. Authorization is a backend responsibility; an AI model or hidden UI control is never an authorization boundary.

## 2. Identity baseline

- Use Django's supported user model, configured appropriately before the first migration.
- Hash passwords using Argon2id through a maintained, supported implementation.
- Require secure password reset and account recovery flows.
- Support MFA for privileged users.
- Use secure session management or short-lived access tokens where justified by the client architecture.
- If refresh tokens are used, rotate them, detect reuse where feasible, and support revocation.
- Protect cookies with Secure, HttpOnly and appropriate SameSite settings when cookie sessions are used.
- Apply login throttling and suspicious-activity monitoring.

## 3. Membership and tenant selection

A user may be a member of one or more hotels. A membership has a status and assigned roles/permissions. The active tenant is selected from verified memberships, never from an arbitrary request or model argument.

On each request:
1. Authenticate the user.
2. Resolve the requested tenant context.
3. Verify active membership.
4. Resolve branch scope.
5. Evaluate action and resource permissions.
6. Execute the operation within tenant scope.
7. Record audit events for sensitive actions.

## 4. Authorization model

Use role-based access control with fine-grained permissions. Multiple roles may be assigned where policy allows. Permissions should express actions and resources, such as viewing guest records, managing reservations, recording refunds or exporting financial reports.

Enforce authorization in service functions and API boundaries. Background jobs and MCP tools must apply equivalent checks. The AI agent may request an action but cannot grant itself permission.

## 5. Privileged and sensitive operations

Require additional approval or re-authentication where policy defines it, especially for:
- Refunds or financial adjustments.
- Sensitive guest-data exports.
- Staff/permission changes.
- Sending external communications at scale.
- Destructive or irreversible actions.

Approval records must identify requester, approver, tenant, action, target, timestamp and outcome.

## 6. Audit requirements

Record actor, tenant, action, resource type/identifier, timestamp, outcome and correlation ID for sensitive operations. Avoid storing unnecessary personal data or secrets in audit payloads. Audit records should be tamper-resistant under the deployment's threat model.

## 7. Session and account lifecycle

Define account invitation, activation, suspension, password reset, MFA enrollment/recovery, session expiration, logout, token revocation and membership removal. Removing a membership must invalidate or re-evaluate active sessions and cached authorization.

## 8. Security tests

Test:
- Unauthenticated access.
- Invalid, expired and revoked credentials.
- Disabled users and memberships.
- Missing permissions.
- Branch boundary violations.
- Cross-tenant reads and writes.
- Role escalation attempts.
- Refresh-token replay and revocation where applicable.
- AI and MCP attempts to bypass authorization.

## Tenant AI identity and context

Every AI request and tool call must use backend-verified user identity, active tenant/hotel, authorized branch scope, membership status, roles, permissions and correlation ID. The client may request a tenant/branch switch only among verified memberships and branch grants. Never trust tenant, branch or permission claims from an LLM, prompt, retrieved document or untrusted client field.

Conversations, messages, memory, agent runs, tool executions, approvals, knowledge retrieval and AI audit records are tenant-scoped and branch-scoped where applicable. Agents act on behalf of the authenticated user and cannot elevate privileges. Re-check authorization at execution time, including after approval or delay.

Only authorized tenant administrators may change tenant branding. Platform administrators control platform-wide defaults and allowed customization options. Branding changes are audited and cannot alter security policy.
