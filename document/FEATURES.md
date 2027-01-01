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
