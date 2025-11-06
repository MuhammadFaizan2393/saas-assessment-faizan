from playwright.sync_api import Page

class BoardsPage:
    def __init__(self, page: Page):
        self.page = page
    def create_board(self, name: str):
        self.page.click('[data-testid="new-board"]')
        self.page.fill('[data-testid="board-name"]', name)
        self.page.click('[data-testid="save-board"]')
        self.page.wait_for_selector(f'text="{name}"')
    def rename_board(self, old_name: str, new_name: str):
        # small note: selector might change if name has special chars
        self.page.click(f'[data-testid="board-options-{old_name}"]')
        self.page.click('[data-testid="rename-board"]')
        self.page.fill('[data-testid="board-name"]', new_name)
        self.page.click('[data-testid="save-board"]')
        self.page.wait_for_selector(f'text="{new_name}"')
    def archive_board(self, name: str):
        self.page.click(f'[data-testid="board-options-{name}"]')
        self.page.click('[data-testid="archive-board"]')
        self.page.click('[data-testid="confirm-archive"]')
        self.page.wait_for_timeout(500)
        assert not self.page.is_visible(f'text="{name}"')
