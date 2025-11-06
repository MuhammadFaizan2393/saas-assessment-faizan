import os, time
from tests.e2e.pages.auth_page import AuthPage

def test_login_with_remember_me(page):
    # using Faizan's test account (example)
    email = os.getenv('TEST_MEMBER_EMAIL','mfaizan2393@gmail.com')
    password = os.getenv('TEST_MEMBER_PASSWORD','Password123!')
    auth = AuthPage(page)
    auth.goto()
    auth.login(email, password, remember=True)
    cookies = page.context.cookies()
    session_cookie = next((c for c in cookies if c['name'] in ('session','token')), None)
    assert session_cookie is not None, 'session cookie not set'
    now = time.time()
    # allow cookie with no expiry (0) or at least ~6 days ahead
    assert session_cookie['expires'] == 0 or session_cookie['expires'] > now + 6*24*3600
    page.reload()
    assert page.is_visible('[data-testid="boards-list"]')
    print('Verifying that remember-me persisted (quick check)')  # debug-ish print
