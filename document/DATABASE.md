# Database Design

## 1. Database baseline

PostgreSQL is the authoritative relational database. Django ORM owns normal business persistence. Enable pgvector for embeddings when the knowledge phase is implemented. Redis is not a replacement for durable relational records.

The schema below is a logical domain model; exact Django models and migrations are implementation deliverables.

## 2. Core entities

| Domain | Logical entities |
|---|---|
| Tenant | Hotel, Branch |
| Identity | User, EmployeeProfile, Membership, Role, Permission, RoleAssignment |
| Inventory | RoomType, Room, RoomStatusHistory |
| Guest | Guest, GuestContact / GuestProfile as justified |
| Reservation | Reservation, ReservationRoom / Allocation, ReservationEvent |
| Finance | PaymentRecord, RefundRecord, InvoiceRecord |
| Operations | HousekeepingTask, MaintenanceTask |
| Knowledge | KnowledgeDocument, DocumentVersion, DocumentChunk, Embedding |
| AI | Conversation, AgentRun, ToolExecution, ApprovalRequest |
| Governance | AuditEvent, BusinessEvent |

Avoid duplicating data when a relationship or normalized table is more appropriate.

## 3. Tenant ownership

- Hotel is the tenant root.
- Tenant-owned records must include a non-null hotel reference, directly or through a rigorously enforced ownership relationship.
- Branch-owned records must also reference a branch where applicable.
- Enforce that related records belong to the same tenant; do not rely on application form validation alone.
- Users may have memberships in multiple hotels. Membership determines which tenant context is authorized.
- Platform-level records must be explicitly distinguished from tenant-owned records.

## 4. Integrity rules

- Use foreign keys and database constraints for required relationships.
- Use unique constraints with tenant scope, such as a room number unique within a branch where the business rule requires it.
- Validate reservation date ranges and guest/room capacity.
- Prevent overlapping room allocations with transactional checks and, where suitable, PostgreSQL exclusion constraints.
- Use decimal/numeric types for money, never binary floating point.
- Store currency explicitly with financial amounts.
- Preserve source values and audit changes; do not silently rewrite historical financial records.
- Use explicit status enums/choices with documented transition rules.
- Use timezone-aware timestamps and a consistent UTC storage strategy.

## 5. Tenant security

Use PostgreSQL Row-Level Security as defense in depth. Application services must still enforce tenant scope. Set tenant context only after verifying membership, scope it safely to transactions, and prevent connection-pool context leakage. Restrict database roles and ensure background jobs establish their own verified tenant context.

Test RLS under the same database roles used by the application. Superuser and table-owner bypass behavior must not be mistaken for successful isolation.

## 6. Indexing and query design

Plan indexes for:
- Tenant and branch filters.
- Reservation dates and statuses.
- Room identifiers and availability lookups.
- Guest search fields, with privacy-aware indexing.
- Task assignment and status.
- Audit event time and actor.
- Knowledge document tenant, visibility and version.

Use query plans and representative data before adding speculative indexes. Paginate large result sets.

## 7. Knowledge storage

Store document metadata and versions relationally. Keep original files in private object storage. Chunks must retain tenant, document, version, visibility and source-location metadata. Embeddings use pgvector with a documented embedding model/version and dimensions. Apply tenant and access filters before vector or keyword retrieval.

## 8. Retention and privacy

Define retention, deletion, archival and backup policies before production. Deletion workflows must consider linked records, legal retention, audit integrity, object storage and vector indexes. Assess applicable Rwanda privacy and cross-border processing obligations.

## 9. Migration discipline

- Schema changes must be committed as Django migrations.
- Review generated migrations before applying.
- Back up before production migrations.
- Prefer backward-compatible expand/migrate/contract changes.
- Test migration forward and rollback behavior in a safe environment.

## White-label and AI tenant data model

The logical schema must include tenant-owned records such as TenantBranding (logo object reference, color tokens, typography, assistant name/avatar, welcome message and version); optional BranchBrandingOverride; AIConversation; AIMessage; AIMemory/MemoryItem; AgentRun; ToolExecution; ApprovalRequest; and ModelUsage. All AI records must have tenant ownership and optional branch scope where applicable. Same-tenant relationships must be enforced by database constraints and service validation.

Conversations, messages, memory, vector chunks and embeddings must never be retrievable across tenants. Include tenant and branch identifiers in appropriate indexes and constraints. Every knowledge chunk and embedding carries tenant ownership and applicable branch/visibility scope. Apply verified tenant and branch filters before vector candidate content is exposed to the model; do not rely only on post-filtering.

## Phase 1 implemented schema

The additive `tenants` migration defines `Hotel` as the tenant root and `HotelBranding` as a one-to-one tenant-owned branding record. The branding table stores private object keys rather than image binaries and enforces positive branding versions and six-digit hex color values. Hotel and branding uniqueness constraints are database-backed. No RLS is implemented in Phase 1; full membership and RLS isolation remains Phase 2.

Transactions use `django.db.transaction.atomic()` for hotel plus branding creation and branding updates. Django migrations are additive and must remain reproducible with `makemigrations --check --dry-run`.
