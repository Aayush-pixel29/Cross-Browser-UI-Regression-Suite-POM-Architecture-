from pages.base_page import BasePage
from playwright.sync_api import Page

class HomePage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.url = "https://aiportfolio-kappa.vercel.app"
        
        # Locators
        # 'Work' / 'Projects' link in the navigation
        self.projects_link = self.page.locator("nav div").filter(has_text="work").first
        
        # Contact form elements
        self.name_input = self.page.get_by_placeholder("Name")
        self.email_input = self.page.get_by_placeholder("Email")
        self.message_input = self.page.get_by_placeholder("Message")
        self.submit_button = self.page.get_by_role("button", name="Send Message")
        
    def load(self):
        """Load the homepage."""
        self.navigate(self.url)

    def click_projects(self):
        """Click the Projects/Work link in the navigation."""
        self.projects_link.click()

    def fill_contact_form(self, name: str, email: str, message: str):
        """Fill out the contact form."""
        if name:
            self.name_input.fill(name)
        if email:
            self.email_input.fill(email)
        if message:
            self.message_input.fill(message)
            
    def submit_contact_form(self):
        """Submit the contact form."""
        self.submit_button.click()
