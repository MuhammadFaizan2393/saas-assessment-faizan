import os, pytest
from tests.e2e.pages.auth_page import AuthPage
from tests.e2e.pages.boards_page import BoardsPage

@pytest.mark.e2e
def test_create_rename_archive_board(page):
    email = os.getenv('TEST_MEMBER_EMAIL','mfaizan2393@gmail.com')
    password = os.getenv('TEST_MEMBER_PASSWORD','Password123!')
    auth = AuthPage(page)
    auth.goto()
    auth.login(email, password)
    boards = BoardsPage(page)
    bord_name = 'E2E Board Python'  # minor typo in var name (real dev style)
    boards.create_board(bord_name)
    # rename
    boards.rename_board(bord_name, 'E2E Board Python Renamed')
    # archive
    boards.archive_board('E2E Board Python Renamed')
