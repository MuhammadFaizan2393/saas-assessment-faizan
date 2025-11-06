# Boards SaaS QA — Assessment (Playwright Python)

**Repository:** `saas-assessment-faizan`  
**Author:** Muhammad Faizan ([@MuhammadFaizan2393](https://github.com/MuhammadFaizan2393))  
**Contact:** [mfaizan2393@gmail.com](mailto:mfaizan2393@gmail.com)

---

## Overview

This repository is the submission for the **SaaS Application Product Tester (Automated & Manual)** assessment for the **Boards module**.  
The scope covers both **manual QA documentation** and **automated testing** using **Playwright (Python)**, **pytest**, and **requests**.

---

##  Contents

-  Test Plan, Charters, Test Cases, Cross-Browser Matrix, Defects, Traceability Matrix, Test Summary  
-  Automated Playwright (Python) tests using the Page Object Model  
-  API tests using `pytest` + `requests`  
-  k6 performance smoke test → `perf/boards_smoke.js`  
-  Postman collection → `docs/Boards.postman_collection.json`  
-  GitHub Actions CI workflow → runs on `push` and `pull_request`  
-  Artifacts folder (screenshots, reports placeholders)

---

## ️ Setup Instructions

### Clone the repository
```
git clone https://github.com/MuhammadFaizan2393/saas-assessment-faizan.git
cd saas-assessment-faizan
```

### Create and activate a virtual environment
```
python -m venv venv
source venv/bin/activate      # macOS/Linux
venv\Scripts\activate         # Windows
```

### Install dependencies
```
pip install -r requirements.txt
playwright install
```

---

## Running the Tests

###  Run all Playwright E2E tests
```
pytest -v tests/e2e
```

###  Run API tests
```
pytest -v tests/api
```

###  Run smoke subset
```
pytest -v -m "smoke"
```

###  Run headless (for CI)
```
pytest --headless --html=artifacts/reports/report.html
```

---

##  Environment Variables

Create a `.env` file in the project root or export these variables before running tests:

```
BASE_URL="https://demo.boards-app.qa"
TEST_MEMBER_EMAIL="mfaizan2393@gmail.com"
TEST_MEMBER_PASSWORD="YourTestPassword"
TEST_VIEWER_EMAIL="viewer.qa@demo.com"
TEST_VIEWER_PASSWORD="ViewerTestPass"
TEST_TENANT_ID="tenantA"
```

---

##  Folder Structure

```
saas-assessment-faizan/
│
├── tests/
│   ├── e2e/                  # Playwright UI tests
│   ├── api/                  # API tests
│   └── helpers/              # Common utils, selectors
│
├── perf/                     # k6 performance scripts
├── docs/                     # Manual QA documentation
├── artifacts/                # Screenshots & reports
├── .github/workflows/qa.yml  # CI workflow
└── requirements.txt
```

---

##  Known Issues / TODOs
- [ ] Safari drag-drop flaky behavior (skipped in CI)
- [ ] Verify timezone offset in audit logs
- [ ] “Remember me” cookie expiry not automated
- [ ] Optimize element selectors for stability

---

##  CI/CD
GitHub Actions workflow runs automatically on:
```yaml
on: [push, pull_request]
```
It executes Playwright + API tests in headless mode and uploads the test report as an artifact.

---

## Contact

**Muhammad Faizan**  
💼 [GitHub: @MuhammadFaizan2393](https://github.com/MuhammadFaizan2393)  
📧 [mfaizan2393@gmail.com](mailto:mfaizan2393@gmail.com)
