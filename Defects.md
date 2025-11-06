# Example Defects

1) Title: Viewer can delete a card (RBAC bypass)
Env/Build: qa-2025-11-06
Severity/Priority: Critical / P1
Preconditions: viewerA exists (tenant=tenantA), card exists
Steps:
  - Login as viewerA (mfaizan2393@gmail.com)
  - Delete a card via UI or API
Expected: UI disabled and API returns 403
Actual: API returned 200 and card deleted
Evidence: artifacts/screens/viewer-delete-card.png
Suspected cause: Missing server-side RBAC check for delete

2) Title: Boards list shows TenantB boards to TenantA user (data leakage)
Severity: Critical
Steps:
  - Login as memberA (tenant=tenantA)
  - Observe board 'TenantB Board' visible
Expected: Only tenant A boards visible
Actual: Tenant B board visible
Evidence: artifacts/screens/tenant-leak.png
Suspected cause: Backend filter by tenant missing or token tenant mismatch
