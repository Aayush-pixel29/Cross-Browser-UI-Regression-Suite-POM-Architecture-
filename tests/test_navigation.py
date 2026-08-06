import re
from playwright.sync_api import Page, expect
from pages.home_page import HomePage

def test_page_loads_and_title_is_correct(page: Page):
    home_page = HomePage(page)
    home_page.load()
    
    # Verify the page loaded correctly and title is expected
    expect(page).to_have_title(re.compile(r"Aayush Shelar | AI Engineer", re.IGNORECASE))

def test_clicking_projects_link(page: Page):
    home_page = HomePage(page)
    home_page.load()
    
    # Click the projects (work) link
    home_page.click_projects()
    
    # Verify the projects section becomes visible or is targeted
    projects_section = page.locator("#work")
    expect(projects_section).to_be_visible()
