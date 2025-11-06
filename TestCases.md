# Test Cases (selected)

- TC-BOARD-001: Create board with valid name — Member -> Expect 201, board visible, audit logged.
- TC-BOARD-002: Create board with >60 chars — Expect validation error, API 400.
- TC-BOARD-003: Rename board (owner) — Expect 200 and audit.
- TC-BOARD-004: Archive board — Expect archived flag and not visible in active list.
- TC-CARD-001: Create card title ≤120 chars — Expect 201, visible in column.
- TC-CARD-002: Move card between columns (drag-drop) — UI & API reflect move.
- TC-RBAC-001: Viewer cannot edit board — UI disabled; API 403.
- TC-TENANT-001: Tenant isolation — GET /boards returns only tenantId matching token.
- TC-AUTH-001: Remember-me persists 7 days — cookie expiry check.
- TC-AUDIT-001: Audit entry on create/update/delete — audit contains user, tenant, timestamp.
