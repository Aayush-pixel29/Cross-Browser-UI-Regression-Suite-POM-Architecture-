# UI Automation Regression Suite

This repository contains a modern UI Automation Regression suite built with Python, `pytest`, and `playwright`, implementing the industry-standard Page Object Model (POM) pattern.

The target application for this framework is: [https://aiportfolio-kappa.vercel.app](https://aiportfolio-kappa.vercel.app)

## Project Structure
```text
.
├── requirements.txt           # Python dependencies
├── pages/                     # Page Object Model classes
│   ├── base_page.py           # Base page with common Playwright operations
│   └── home_page.py           # Locators and interactions for the Home Page
├── tests/                     # Test suites
│   ├── test_navigation.py     # Verifies page loads, title, and link navigation
│   └── test_contact_form.py   # Validates contact form negative scenarios (invalid emails)
└── README.md                  # Instructions and project documentation
```

## Setup & Installation

1. **Clone the repository** (or navigate to your local folder):
   ```bash
   # Make sure you are in the project root folder
   cd your-repo-folder
   ```

2. **Create a virtual environment (Optional but recommended)**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install Dependencies**:
   Install `pytest` and `pytest-playwright` from the requirements file.
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Playwright Browsers**:
   This command downloads the browser binaries (Chromium, Firefox, WebKit) that Playwright needs to drive the UI.
   ```bash
   playwright install
   ```

## Running the Test Suite

Run the tests via the `pytest` CLI. 

To run tests headlessly (in the background):
```bash
pytest tests/
```

To run tests in **headed mode** (so you can watch the browser execute the actions):
```bash
pytest tests/ --headed
```

To run tests with a slow motion delay (helps you see what's happening):
```bash
pytest tests/ --headed --slowmo 1000
```

To view HTML reports of the run (if you install `pytest-html`):
```bash
pytest tests/ --html=report.html
```

## Why This Architecture?
- **Page Object Model (POM)**: Ensures test scripts are separated from UI locators, making the suite extremely scalable and resilient to frontend changes.
- **Playwright**: Offers modern, auto-waiting locators and native cross-browser support which outpaces older tools like Selenium.
- **Pytest**: Provides a clean, flexible runner and robust fixture capabilities.
