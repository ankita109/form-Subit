"""
Configuration file for Beacons of Hope Voting Automation
Update these settings based on your form structure
"""

import os

# ============================================================================
# FORM CONFIGURATION
# ============================================================================

# Form URL - Using the exhibition website URL
FORM_URL = "https://exhibition.skoch.in/beacons-of-hope-voting/"

# Alternative: Direct Google Forms URL (both work the same)
# FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSeefBMYG8trwS0rx-gkC9JNQntJHwxNv1qXxW-v8uEbzGrUzQ/viewform"

# ============================================================================
# FORM FIELD SELECTORS
# ============================================================================
# Update these selectors based on your actual form fields
# You can use CSS selectors, XPath, or element IDs

FORM_SELECTORS = {
    # Google Forms uses entry.XXXXXX naming convention
    'first_name': {
        'type': 'xpath',
        'selector': '//input[@name="entry.82537205"]',
        'required': True
    },
    'last_name': {
        'type': 'xpath',
        'selector': '//input[@name="entry.699138706"]',
        'required': True
    },
    'designation': {
        'type': 'xpath',
        'selector': '//input[@name="entry.1578616250"]',
        'required': True
    },
    'email': {
        'type': 'xpath',
        'selector': '//input[@name="entry.1423769822"]',
        'required': True
    },
    'organization_name': {
        'type': 'xpath',
        'selector': '//input[@name="entry.524309291"]',
        'required': True
    },
    'organization_city': {
        'type': 'xpath',
        'selector': '//input[@name="entry.726699506"]',
        'required': True
    },
    'organization_state': {
        'type': 'xpath',
        'selector': '//div[@role="radiogroup"][@aria-labelledby="i31 i34"]//div[@data-value="{value}"]',
        'required': True,
        'input_type': 'radio'
    },
    'mobile_number': {
        'type': 'xpath',
        'selector': '//input[@name="entry.609066048"]',
        'required': True
    },
    'project_choice': {
        'type': 'xpath',
        'selector': '//div[@role="radiogroup"][@aria-labelledby="i149 i152"]//div[@data-value="{value}"]',
        'required': True,
        'input_type': 'radio'
    },
    'terms_acceptance': {
        'type': 'xpath',
        'selector': '//div[@data-value="I accept the terms & conditions"]',
        'required': True,
        'input_type': 'radio'
    },
    'captcha': {
        'type': 'xpath',
        'selector': '//input[@name="entry.108996083"]',
        'required': True
    },
    'submit_button': {
        'type': 'xpath',
        'selector': '//div[@role="button"][@aria-label="Submit"]',
        'required': True
    }
}

# ============================================================================
# BROWSER CONFIGURATION
# ============================================================================

# Browser choice: 'chrome' or 'firefox'
BROWSER = 'chrome'

# Headless mode (run without opening browser window)
HEADLESS = False

# Browser window size
WINDOW_SIZE = (1920, 1080)

# ============================================================================
# TIMING CONFIGURATION
# ============================================================================

# Maximum time to wait for page to load (seconds)
PAGE_LOAD_TIMEOUT = 30

# Maximum time to wait for elements to appear (seconds)
IMPLICIT_WAIT = 10

# Explicit wait for specific elements (seconds)
EXPLICIT_WAIT = 15

# Delay between form submissions (seconds) - to avoid overwhelming the server
SUBMISSION_DELAY = 3

# Delay between filling fields (seconds) - to simulate human behavior
FIELD_FILL_DELAY = 0.5

# ============================================================================
# DATA SOURCE CONFIGURATION
# ============================================================================

# Data source: 'manual', 'excel', or 'csv'
DATA_SOURCE = 'manual'

# Excel/CSV file path (if using file-based data source)
DATA_FILE = 'form_data.xlsx'

# Excel sheet name (if using Excel)
EXCEL_SHEET = 'Sheet1'

# ============================================================================
# LOGGING CONFIGURATION
# ============================================================================

# Enable logging
ENABLE_LOGGING = True

# Log file path
LOG_FILE = 'logs/automation.log'

# Log level: 'DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'
LOG_LEVEL = 'INFO'

# ============================================================================
# SCREENSHOT CONFIGURATION
# ============================================================================

# Take screenshots on errors
SCREENSHOT_ON_ERROR = True

# Screenshot directory
SCREENSHOT_DIR = 'screenshots'

# Take screenshot after successful submission
SCREENSHOT_ON_SUCCESS = False

# ============================================================================
# RETRY CONFIGURATION
# ============================================================================

# Number of retries on failure
MAX_RETRIES = 3

# Delay between retries (seconds)
RETRY_DELAY = 5

# ============================================================================
# MANUAL DATA (if DATA_SOURCE = 'manual')
# ============================================================================

# Single form submission data
MANUAL_DATA = {
    'first_name': 'Priya',
    'last_name': 'Kumari',
    'designation': 'N/A',
    'email': 'priya456@gmail.com',
    'organization_name': 'N/A',
    'organization_city': 'N/A',
    'organization_state': 'Jharkhand',  # Must match exactly from the state list
    'mobile_number': '9876783210',  # Must start with 6-9 and be 10 digits
    'project_choice': 'Behavioural Transformation through Cultural Integration for Wildlife Protection in Palamu Tiger Reserve - Palamu Tiger Reserve, Jharkhand Forest Department',  # FIXED - Do not change
    'terms_acceptance': 'I accept the terms & conditions',  # Note: HTML uses &amp; but we use &
    'captcha': '70'  # Answer to 50+20=?
}

# Multiple submissions (list of dictionaries)
MANUAL_DATA_BULK = [
    {
        'first_name': 'Priyanka',
        'last_name': 'Pandey',
        'designation': 'Manager',
        'email': 'priyanka.pandey@gmail.com',
        'organization_name': 'Health Org',
        'organization_city': 'Mumbai',
        'organization_state': 'Maharashtra',
        'mobile_number': '9876543210',
        'project_choice': 'Behavioural Transformation through Cultural Integration for Wildlife Protection in Palamu Tiger Reserve - Palamu Tiger Reserve, Jharkhand Forest Department',
        'terms_acceptance': 'I accept the terms & conditions',
        'captcha': '70'
    },
    {
        'first_name': 'Beauty',
        'last_name': 'Jane',
        'designation': 'Director',
        'email': 'beauty.jane@gmail.com',
        'organization_name': 'finance Org',
        'organization_city': 'Delhi',
        'organization_state': 'Delhi',
        'mobile_number': '8765432109',
        'project_choice': 'Behavioural Transformation through Cultural Integration for Wildlife Protection in Palamu Tiger Reserve - Palamu Tiger Reserve, Jharkhand Forest Department',
        'terms_acceptance': 'I accept the terms & conditions',
        'captcha': '70'
    }
]

# ============================================================================
# ADVANCED CONFIGURATION
# ============================================================================

# Handle iframes (if form is inside an iframe)
FORM_IN_IFRAME = False
IFRAME_SELECTOR = 'iframe#form-iframe'  # UPDATE if needed

# Handle alerts/popups
HANDLE_ALERTS = True

# Close browser after completion
CLOSE_BROWSER_ON_COMPLETION = False  # Set to False to keep browser open for inspection

# ============================================================================
# VALIDATION CONFIGURATION
# ============================================================================

# Validate email format
VALIDATE_EMAIL = True

# Validate phone format (basic validation)
VALIDATE_PHONE = False

# Required field validation
VALIDATE_REQUIRED_FIELDS = True

