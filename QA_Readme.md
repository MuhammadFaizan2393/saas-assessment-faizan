# How to run (local) - Quick guide

1. Create virtualenv and install:
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   playwright install

2. Set env vars (example):
   export BASE_URL=http://qa.example.com
   export TEST_MEMBER_EMAIL=mfaizan2393@gmail.com
   export TEST_MEMBER_PASSWORD=Password123!
   export TEST_VIEWER_EMAIL=viewerA@example.com
   export TEST_VIEWER_PASSWORD=Password123!
   export TEST_TENANT_ID=tenantA

3. Run tests:
   pytest -q

Notes:
- CI workflow is in .github/workflows/qa.yml and runs on push & pull_request.
- I tried this on Chrome; Safari had small issues (see Charters.md).

-- Faizan (@MuhammadFaizan2393)
