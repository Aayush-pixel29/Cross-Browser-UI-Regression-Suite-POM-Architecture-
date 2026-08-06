from playwright.sync_api import Page, Locator

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url: str):
        """Navigate to a specific URL."""
        self.page.goto(url)

    def wait_for_selector(self, selector: str) -> Locator:
        """Wait for a selector and return its locator."""
        return self.page.locator(selector).first

    def wait_for_load_state(self, state: str = "networkidle"):
        """Wait for the page to reach a specific load state."""
        self.page.wait_for_load_state(state)
        
    def get_title(self) -> str:
        """Return the page title."""
        return self.page.title()
