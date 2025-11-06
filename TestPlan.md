# Test Plan — Boards Module (SaaS multi-tenant)
**Author:** Muhammad Faizan
**Date:** 2025-11-06
**Product:** Boards (multi-tenant SaaS)

Scope: Functional + security of tenant isolation, RBAC, auth persistence (remember-me), board/card CRUD/flows, audit logging, REST API conformance, cross-browser smoke.
Out-of-scope: Deep load/performance beyond smoke scenario, full accessibility/perf tuning, mobile native apps.
Assumptions: Sample API available (/api/v1/*). Test environement has seeded tenants A/B and test users with roles Admin/Member/Viewer. Reliable test-selectors (data-testid) available.

Risks: tenant isolation (CRITICAL), RBAC misconfiguration, remember-me cookie lifetime, drag-drop fragility.
Test Levels: Smoke, Functional/Regression, Exploratory, API, Performance smoke.
Entry Criteria: QA deployment, seeded test accounts (see TEST_*.env), health-check endpoints available.
Exit Criteria: All @smoke tests PASS, no open critical defects blocking release.

-- small note: I noticed different timestamp formats in audit logs (UTC vs local)- verify.
