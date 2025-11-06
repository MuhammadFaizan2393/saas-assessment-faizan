import os, pytest, time
from playwright.sync_api import sync_playwright

BASE_URL = os.getenv('BASE_URL', 'http://localhost:3000')

@pytest.fixture(scope='session')
def pw():
    with sync_playwright() as p:
        yield p

@pytest.fixture
def browser(pw):
    # TODO: maybe run headful during debug
    b = pw.chromium.launch(headless=True)
    yield b
    b.close()

@pytest.fixture
def context(browser):
    ctx = browser.new_context()
    yield ctx
    ctx.close()

@pytest.fixture
def page(context):
    p = context.new_page()
    yield p
    p.close()

def ui_login(page, email, password, remember=False):
    page.goto(f"{BASE_URL}/login")
    page.fill('[data-testid="email"]', email)
    page.fill('[data-testid="password"]', password)
    if remember:
        page.check('[data-testid="remember-me"]')
    page.click('[data-testid="login-button"]')
    # sometimes need slightly longer wait due to animations
    page.wait_for_selector('[data-testid="boards-list"]', timeout=7000)
