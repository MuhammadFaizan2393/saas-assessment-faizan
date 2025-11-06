import os, requests, pytest

def ui_login(page, email, password):
    page.goto(os.getenv('BASE_URL','http://localhost:3000') + '/login')
    page.fill('[data-testid="email"]', email)
    page.fill('[data-testid="password"]', password)
    page.click('[data-testid="login-button"]')
    page.wait_for_selector('[data-testid="boards-list"]')

@pytest.mark.e2e
def test_viewer_cannot_edit(page):
    viewer_email = os.getenv('TEST_VIEWER_EMAIL','viewerA@example.com')
    viewer_password = os.getenv('TEST_VIEWER_PASSWORD','Password123!')
    ui_login(page, viewer_email, viewer_password)
    # UI: new-board should not be present
    assert page.locator('[data-testid="new-board"]').count() == 0
    base = os.getenv('BASE_URL','http://localhost:3000')
    r = requests.post(f"{base}/api/v1/auth/login", json={'email': viewer_email, 'password': viewer_password})
    assert r.status_code == 200
    token = r.json().get('token')
    headers = {'Authorization': f'Bearer {token}'}
    create = requests.post(f"{base}/api/v1/boards", json={'name':'Bad Board'}, headers=headers)
    assert create.status_code in (401,403)
