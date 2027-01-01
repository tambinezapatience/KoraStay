# Feature Catalogue

This catalogue defines intended product capabilities. A feature is not implemented merely because it appears here.

## 1. Platform and tenant administration
- Create and manage hotel tenants.
- Configure hotel profile, timezone, locale and currency.
- Manage branches.
- Support platform administration separately from hotel administration.
- Enforce tenant lifecycle and suspension rules.

## 2. Employees and permissions
- Invite and manage employees.
- Maintain hotel memberships.
- Assign roles and fine-grained permissions.
- Support branch-scoped access.
- Audit access and permission changes.

## 3. Room inventory
- Configure room types, capacity, amenities and descriptions.
- Register physical rooms and room identifiers.
- Track operational room status.
- Maintain room status history.
- Prevent conflicting allocations.

## 4. Guests
- Register and update guest profiles.
- Search authorized guest records.
- Associate guests with reservations and stays.
- Minimize exposure of personal information.
- Support data correction and retention workflows.

## 5. Reservations and availability
- Create, update, cancel and retrieve reservations.
- Check availability for requested dates and occupancy.
- Validate room allocation and reservation state transitions.
- Preserve reservation history.
- Prevent overlapping confirmed allocations.

## 6. Front desk
- View authorized arrivals and departures.
- Check guests in and out.
- Record stay events.
- Coordinate room readiness with housekeeping.
- Provide clear conflict and exception handling.

## 7. Finance records
- Manually record payments, refunds and invoices.
- Maintain exact amounts, currency, dates and references.
- Support authorized finance reports.
- Preserve corrections and audit history.
- No payment gateway or online payment processing in v1.

## 8. Housekeeping and maintenance
- Create and assign tasks.
- Track task priority, status and due dates.
- Associate tasks with rooms and branches.
- Record completion, exceptions and responsible staff.
- Keep room readiness synchronized with approved operational rules.

## 9. Reports and business intelligence
- Occupancy and reservation reports.
- Arrivals, departures and operational reports.
- Authorized financial summaries.
- Export with tenant and permission filters.
- Later forecasting and demand analysis after reliable data foundations exist.

## 10. Knowledge management
- Upload private hotel documents.
- Validate file type, size and permissions.
- Version documents and maintain effective dates.
- Extract, chunk, embed and index content.
- Hybrid retrieval with tenant and visibility filters.
- Return citations and source locations.

## 11. AI assistant and agents
Initial agents:
- Supervisor.
- Reporting.
- Knowledge.
- Reservation.
- Reception.
- Email.

Later agents:
- Finance.
- Housekeeping.
- Customer Support.
- Business Intelligence.
- Marketing.

Agents must execute real work only through controlled tools. Sensitive operations require approval as configured. Voice processing and voice agents are excluded from v1.

## 12. Notifications and email
- Integrate email through secure OAuth where approved.
- Separate read and send permissions.
- Draft before sending where policy requires.
- Audit externally visible actions.
- Keep provider credentials out of prompts and logs.

## 13. Predictive intelligence (later phase)
- Occupancy forecasting.
- Revenue forecasting.
- Demand analysis.
- Housekeeping optimization.
- Pricing recommendations with human decision authority.

## 14. Cross-cutting feature requirements

Every feature must define tenant ownership, permissions, validation, audit behavior, error states, tests, retention implications and documentation updates.

## Fully white-labeled tenant AI

Every hotel tenant receives its own branded AI assistant. Authorized tenant administrators can customize logo, assistant avatar, primary/secondary/accent colors, approved typography, assistant name and welcome message. Optional branch-level overrides may be supported. Branding does not grant permissions or change data isolation.

## Tenant-specific AI capabilities

Each tenant's AI experience is intended to support:
1. Hotel operations assistant for room availability, housekeeping, bookings and guest needs.
2. Room recommendation agent using capacity, amenities, price and verified availability.
3. Housekeeping coordinator for cleaning priorities, room-status changes and maintenance alerts.
4. Revenue and occupancy agent for tenant-scoped demand analysis and pricing/occupancy recommendations; human authority is required for price changes.
5. Semantic search using pgvector over tenant-authorized knowledge, policies, guest preferences and historical information.
6. Internal workflow agent for authorized audit summaries, reports and request routing.
7. Tenant-safe automation enforcing active membership, branch restrictions and permissions.

Conversations, memory, knowledge, embeddings, guest preferences, operational context, agent runs, tool executions and approvals are tenant-specific. Cross-tenant retrieval/sharing is prohibited. Support Gemini and Groq behind a provider abstraction; provider routing is centrally governed and tenants cannot access provider credentials.
