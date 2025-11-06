import os, requests

BASE_URL = os.getenv('BASE_URL','http://localhost:3000')

def test_list_boards_filtered_by_tenant(auth_token):
    headers = {'Authorization': f'Bearer {auth_token}'}
    r = requests.get(f"{BASE_URL}/api/v1/boards", headers=headers)
    assert r.status_code == 200
    boards = r.json()
    expected_tenant = os.getenv('TEST_TENANT_ID','tenantA')
    for b in boards:
        assert 'tenantId' in b
        assert b['tenantId'] == expected_tenant, f"tenant mismatch: {{b.get('id')}}"

def test_create_board_without_name_negative(auth_token):
    headers = {'Authorization': f'Bearer {auth_token}'}
    r = requests.post(f"{BASE_URL}/api/v1/boards", json={}, headers=headers)
    assert r.status_code == 400

def test_rbac_viewer_cannot_create_board():
    viewer_email = os.getenv('TEST_VIEWER_EMAIL','viewerA@example.com')
    viewer_password = os.getenv('TEST_VIEWER_PASSWORD','Password123!')
    r = requests.post(f"{BASE_URL}/api/v1/auth/login", json={'email': viewer_email, 'password': viewer_password})
    assert r.status_code == 200
    token = r.json()['token']
    headers = {'Authorization': f'Bearer {token}'}
    create = requests.post(f"{BASE_URL}/api/v1/boards", json={'name':'ViewerBadBoard'}, headers=headers)
    assert create.status_code in (401,403)
