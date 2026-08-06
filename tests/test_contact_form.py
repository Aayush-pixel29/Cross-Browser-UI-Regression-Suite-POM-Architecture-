import pytest
from playwright.sync_api import Page, expect
from pages.home_page import HomePage

def test_contact_form_invalid_email(page: Page):
    home_page = HomePage(page)
    home_page.load()
    
    # Fill form with invalid email
    home_page.fill_contact_form(
        name="Test User",
        email="invalid-email-format",
        message="This is a test message to verify validation."
    )
    
    home_page.submit_contact_form()
    
    # The portfolio uses HTML5 form validation (type="email", required)
    # We verify that the email input is correctly identified as invalid by the browser
    is_valid = home_page.email_input.evaluate("node => node.checkValidity()")
    assert is_valid is False, "Expected the email input to fail validation due to invalid format"
    
    # We can also verify the form wasn't submitted (e.g. still visible with data)
    expect(home_page.email_input).to_be_visible()
    
def test_contact_form_missing_required_fields(page: Page):
    home_page = HomePage(page)
    home_page.load()
    
    # Fill only one field, leaving required fields blank
    home_page.fill_contact_form(
        name="",
        email="test@example.com",
        message=""
    )
    
    home_page.submit_contact_form()
    
    # Check that missing fields fail validation
    is_name_valid = home_page.name_input.evaluate("node => node.checkValidity()")
    is_message_valid = home_page.message_input.evaluate("node => node.checkValidity()")
    
    assert is_name_valid is False, "Expected name input to fail validation (required)"
    assert is_message_valid is False, "Expected message input to fail validation (required)"
