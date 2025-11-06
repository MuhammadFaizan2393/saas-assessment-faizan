# Exploratory Charters

## Charter 1 — Validate tenant isolation & RBAC across Boards & Cards
Goal: Prove users from Tenant A never see Tenant B data; RBAC enforcement for board/card operations.
Activities:
- Create board/cards in Tenant A as Admin.
- Login as Tenant B user and assert Tenant A data is not visible in UI and API.
- Attempt token swap / header tampering -> expect 403/401.
- As Viewer role attempt edits -> expect UI disabled & API 403.
Heuristics: SFDIPOT, CRUD. Duration: 60–90 mins.

## Charter 2 — Cross-browser sanity: create/rename/archive board; drag-drop card
Goal: Verify core flows work across Chrome, Firefox, Safari.
Activities:
- Create board, rename, archive; create a card and drag between columns.
- Record differences, capture video/GIF for drag-drop.
Duration: 45–60 mins

Note: Safari sometimes shows a weird scroll issue while dragging. (Observed briefly)
