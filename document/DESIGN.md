# Product and UX Design Guide

## 1. Design objective

Kora Stay should feel like a dependable hotel operations workspace: clear, calm, efficient and usable by staff with different technical experience. The interface must make operational status and permitted next actions easy to understand without hiding important details.

This document defines design principles and workflows, not a final visual specification. Exact branding, colors, typography and component library remain decisions for product approval.

## 2. Design principles

- **Clarity first:** prioritize room, reservation, guest and task status.
- **Role-aware:** show actions relevant to the user's authorized responsibilities; never rely on UI hiding as security.
- **Consistent:** reuse patterns for tables, filters, forms, dialogs, empty states and status indicators.
- **Responsive:** support desktop-first hotel administration and practical tablet/mobile use.
- **Accessible:** keyboard navigation, clear labels, sufficient contrast, focus visibility and meaningful errors.
- **Trustworthy AI:** label AI-generated suggestions, citations, drafts, pending approvals and completed actions distinctly.
- **Safe operations:** destructive or externally visible actions require confirmation and, where policy requires, approval.

## 3. Information architecture

Expected navigation areas:
1. Overview / dashboard.
2. Reservations.
3. Front desk: arrivals, in-house guests and departures.
4. Guests.
5. Rooms and room types.
6. Housekeeping.
7. Maintenance.
8. Finance records and reports.
9. Hotel knowledge and documents.
10. AI assistant and agent activity.
11. Staff, roles and permissions.
12. Hotel and branch settings.
13. Audit log.

Navigation and visibility are role-aware. Backend authorization remains authoritative.

## 4. Core workflows

### Reservation workflow
Search availability → review room options → enter guest and stay details → validate → create or update reservation → show confirmed status and audit event.

Prevent double booking through server-side transactional availability checks. The interface must communicate conflicts and allow staff to correct the request.

### Reception workflow
Review arrivals → open authorized reservation → verify guest details → perform check-in → confirm room assignment and status. Checkout must calculate or display relevant records only from authoritative backend data and confirm the resulting state.

### Housekeeping workflow
View assigned tasks → open room/task context → update task status → record completion or exception → refresh room readiness.

### AI-assisted workflow
Employee asks a question or requests an action → assistant explains intent → checks available tools → requests clarification or approval when required → executes only after authorization/approval → reports verified result or explicit failure.

## 5. UI states

Every data-driven screen should consider:
- Initial/loading state.
- Empty state with a useful next step.
- Success state.
- Validation error.
- Permission denied.
- Not found.
- Conflict (for example, room availability changed).
- Network/server failure with safe retry guidance.
- Partial completion for multi-step workflows.

## 6. Data presentation

- Use consistent date, time, currency and timezone formatting.
- Show the relevant hotel and branch context.
- Distinguish reservation status from payment-record status and room status.
- Do not infer missing financial values.
- Display timestamps and actor identity for important changes where appropriate.
- Paginate large lists and provide clear filters.

## 7. AI interaction design

AI output must distinguish:
- Informational answer with sources.
- Recommendation requiring staff decision.
- Draft awaiting review.
- Action awaiting approval.
- Action in progress.
- Confirmed completion with backend result.
- Failed or rejected action with reason.

Never represent an unexecuted suggestion as a completed hotel operation. Make approval scope, affected records and consequences clear.

## 8. Design decisions requiring approval

- Final brand identity and design tokens.
- Frontend framework and component system.
- Navigation behavior for multi-hotel users.
- Guest-facing portal scope.
- Supported languages and localization requirements.
- Accessibility target and formal design review process.

## White-label tenant branding and AI experience

Kora Stay is fully white-labeled at the tenant experience layer. Each hotel can configure its logo, brand colors, typography, assistant name, avatar and welcome message. Branch-level overrides may be supported. Tenant-facing AI should feel like part of the hotel's own product. Branding is presentation data only and cannot change authorization, tenant selection or retrieval scope.

Each tenant has separate conversations, memory, knowledge sources, citations, agent activity and operational context. The UI must show active hotel/branch context and must not expose another tenant's content in search, history, suggestions, notifications or errors. Switching hotels must switch the authorized AI context without carrying prior tenant context into the new tenant. Clearly distinguish recommendations, drafts, pending approvals and completed actions.
