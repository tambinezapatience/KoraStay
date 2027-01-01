# Product Requirements Document (PRD)

## 1. Product overview

**Product:** Kora Stay  
**Category:** Multi-tenant hotel-management SaaS with controlled AI assistance  
**Primary market context:** Hotels and accommodation businesses, with Rwanda as an initial operating context to evaluate.  
**Status:** Product baseline; implementation has not been established by this document.

Kora Stay provides hotel operators with a centralized platform for daily operations, records, staff access, reporting and hotel-specific knowledge. AI agents assist employees and may execute permitted tasks through auditable, permission-checked tools.

## 2. Problem

Hotel teams often coordinate reservations, rooms, guests, staff, housekeeping, finance records, policies and communications across disconnected processes. This makes information difficult to find, increases repetitive work and creates operational risk.

Kora Stay aims to centralize these workflows while ensuring that each hotel can access only its own data.

## 3. Product goals

1. Provide a reliable operational system for hotels and branches.
2. Enforce strict tenant and role-based data isolation.
3. Support accurate reservations, guest records and room operations.
4. Maintain manually entered payment, refund and invoice records without online payment processing in v1.
5. Give each hotel a controlled, private knowledge base.
6. Let authorized staff use AI to retrieve information, prepare reports and perform approved operations.
7. Keep every sensitive action attributable, auditable and explainable.
8. Support future analytics and forecasting without compromising operational correctness.

## 4. Users and roles

Expected user categories include:
- Platform administrator: manages platform-level configuration and tenant lifecycle.
- Hotel owner/administrator: manages a hotel, branches, staff and permissions.
- Manager: oversees permitted operational and reporting activities.
- Receptionist: handles guest-facing reception, arrivals, departures and reservations within assigned permissions.
- Reservation staff: manages reservation workflows.
- Housekeeping staff: views assigned work and updates task status.
- Finance staff: maintains authorized financial records and reports.
- Customer support staff: handles permitted guest support workflows.
- Guest/customer: accesses only explicitly exposed self-service information and their own records, where such functionality is enabled.

Actual roles and permission granularity must be configurable. A role name alone must never replace a backend permission check.

## 5. Product scope

### Core operational capabilities
- Hotel tenants and branches.
- Employees, memberships, roles and permissions.
- Room types and physical rooms.
- Guests and guest records.
- Reservations and availability.
- Check-in and checkout.
- Manual payment, refund and invoice records.
- Housekeeping and maintenance tasks.
- Operational and financial reporting, subject to authorization.
- Audit history and business events.

### Knowledge and AI capabilities
- Tenant-specific document upload and knowledge management.
- Document processing, chunking, embeddings and hybrid retrieval.
- Citations for policy and knowledge answers.
- Google Gemini API and Groq as supported model providers behind a provider abstraction.
- LangGraph supervisor and specialist-agent workflows.
- MCP tools for controlled business operations and integrations.
- Human approval for sensitive or externally visible actions.

### Explicit v1 exclusions
- Payment gateway integration and online payment processing.
- Voice processing, voice agents and voice orchestration.
- Unrestricted AI-generated SQL or direct LLM database access.
- Cross-tenant data access.
- Unapproved autonomous execution of sensitive operations.

## 6. Functional requirements

### Tenant and access management
- A hotel is an independent tenant.
- Users may have memberships in one or more hotels where permitted.
- Active tenant context must be derived from authenticated membership.
- Every tenant-owned query and mutation must enforce tenant scope.
- Branch-level access must be supported where required.
- Platform-level and hotel-level administration must be separated.

### Hotel operations
- Staff can manage room inventory and room status within their permissions.
- Staff can register and retrieve guest records within their permissions.
- Reservation workflows must validate dates, occupancy and room availability.
- Check-in and checkout must update operational state consistently.
- Financial records must preserve accurate entered values and an audit trail.
- Housekeeping and maintenance tasks must be assignable and trackable.

### AI assistance
- The supervisor classifies a request and routes it to an authorized specialist.
- Agents use explicit allowlisted tools, not arbitrary database access.
- Authorization is evaluated by backend services on every tool invocation.
- The system must distinguish suggestions, drafts, pending approvals, successful actions and failures.
- Agents must not claim an action succeeded until the backend confirms it.
- Policy answers should cite the hotel-specific source documents used.

## 7. Non-functional requirements

- Security: deny by default, tenant isolation, secure secrets and auditable access.
- Privacy: minimize personal data, define retention and deletion, and assess applicable Rwanda data-protection and cross-border processing obligations before launch.
- Reliability: transactional business operations and recoverable background jobs.
- Maintainability: modular Python code, typed interfaces and documented contracts.
- Performance: measurable API, retrieval and background-job service objectives to be defined before production.
- Observability: structured logs, metrics, traces and correlation identifiers without leaking sensitive data.
- Accessibility and usability: consistent, responsive workflows suitable for hotel staff.
- Portability: containerized services and environment-based configuration.

## 8. Success measures

Define measurable targets during product discovery and before production launch. Candidate measures include reservation error rate, time to complete reception workflows, task completion time, report accuracy, AI tool success/failure rates, tenant-isolation test results, API latency, uptime and staff adoption. Do not invent baseline values.

## 9. Acceptance principles

A feature is accepted only when:
- Its requirements and permission rules are documented.
- Positive and negative tests pass.
- Tenant isolation is tested.
- Audit behavior is verified for sensitive operations.
- Failure and retry behavior is understood.
- Documentation and implementation agree.
- No unverified success claims are made.

## White-label tenant AI requirements (authoritative)

Kora Stay AI is fully white-labeled for every tenant. Each hotel can customize its AI experience with its logo, primary/secondary/accent colors, typography, assistant name, avatar, welcome message and approved tenant-specific instructions. Branch-level branding overrides may be supported. Branding is presentation configuration only and never changes authorization.

Every tenant has isolated conversations, history, memory, knowledge sources, embeddings, guest preferences, operational context, agent runs, tool executions, approvals and AI audit visibility. Branch restrictions apply within each tenant. No tenant may access, search, retrieve or share another tenant's data. Shared infrastructure, orchestration code and model-provider connectivity are allowed; tenant data and AI context are not shared. Every AI request must use verified user, tenant, hotel, branch, role and permission context.

Support both Google Gemini API and Groq (the Groq AI inference provider, not X/Twitter) behind a common provider abstraction. Model selection and fallback are platform-policy controlled. Provider keys remain platform secrets and are never exposed to tenants, prompts, clients or logs. Minimize data sent to providers and review provider data-handling terms and cross-border processing before production.

Required tenant AI capabilities:
- Hotel operations assistant for authorized room availability, housekeeping, booking and guest questions.
- Room recommendation agent using capacity, amenities, price and verified availability.
- Housekeeping coordinator for cleaning priorities, room-status changes and maintenance alerts.
- Revenue and occupancy agent for tenant-scoped demand analysis and recommendations; pricing changes require human authority.
- pgvector semantic search over tenant-authorized hotel knowledge, policies, guest preferences and history.
- Internal workflow agent for authorized audit summaries, reports and request routing.
- Tenant-safe automation restricted to active membership, branch scope and permissions.

These are requirements, not claims of implemented functionality.
