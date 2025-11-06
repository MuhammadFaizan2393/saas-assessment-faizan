import os, pytest, requests

BASE_URL = os.getenv('BASE_URL', 'http://localhost:3000')

@pytest.fixture
def base_url():
    return BASE_URL

@pytest.fixture
def auth_token():
    # default member token
    email = os.getenv('TEST_MEMBER_EMAIL','mfaizan2393@gmail.com')
    password = os.getenv('TEST_MEMBER_PASSWORD','Password123!')
    r = requests.post(f"{BASE_URL}/api/v1/auth/login", json={'email': email, 'password': password})
    assert r.status_code == 200, 'login failed - check creds'
    return r.json()['token']
