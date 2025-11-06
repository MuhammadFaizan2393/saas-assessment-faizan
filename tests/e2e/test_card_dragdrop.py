import os, pytest
from tests.e2e.pages.auth_page import AuthPage

@pytest.mark.e2e
@pytest.mark.skip(reason='Flaky on Safari / Firefox - known issue, skip in CI for now')
def test_create_card_and_drag_drop(page):
    email = os.getenv('TEST_MEMBER_EMAIL','mfaizan2393@gmail.com')
    password = os.getenv('TEST_MEMBER_PASSWORD','Password123!')
    auth = AuthPage(page)
    auth.goto()
    auth.login(email, password)
    # open seeded board (should exist)
    page.click('text="Board for Drag"')
    page.click('[data-testid="new-card-button"]')
    page.fill('[data-testid="card-title"]','Card for Drag Python')
    page.click('[data-testid="save-card"]')
    card = page.locator('text=Card for Drag Python')
    assert card.is_visible()
    column2 = page.locator('[data-testid="column-2"]')
    card.drag_to(column2)
    assert page.locator('[data-testid="column-2"] >> text=Card for Drag Python').is_visible()
