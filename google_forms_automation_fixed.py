"""
Beacons of Hope Voting - Google Forms Automation Script
Updated version with exact HTML selectors from the actual form

Usage:
    python3 google_forms_automation_fixed.py
"""

import sys
import time
import logging
import os
from datetime import datetime

# Selenium imports
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    ElementClickInterceptedException,
    ElementNotInteractableException
)

# Import configuration
import config


class GoogleFormsAutomation:
    """
    Automation class specifically for Google Forms
    """
    
    def __init__(self, headless=False):
        """Initialize the automation"""
        self.driver = None
        self.wait = None
        self.headless = headless
        self.setup_logging()
        self.setup_directories()
        
    def setup_logging(self):
        """Setup logging"""
        os.makedirs(os.path.dirname(config.LOG_FILE), exist_ok=True)
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(config.LOG_FILE),
                logging.StreamHandler(sys.stdout)
            ]
        )
        self.logger = logging.getLogger(__name__)
        self.logger.info("="*60)
        self.logger.info("Google Forms Automation Started")
        self.logger.info("="*60)
    
    def setup_directories(self):
        """Create necessary directories"""
        os.makedirs(config.SCREENSHOT_DIR, exist_ok=True)
    
    def setup_browser(self):
        """Setup Chrome browser"""
        self.logger.info("Setting up Chrome browser...")
        
        options = ChromeOptions()
        
        if self.headless:
            options.add_argument('--headless')
            options.add_argument('--disable-gpu')
        
        options.add_argument('--window-size=1920,1080')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        # Try multiple methods to find ChromeDriver
        driver_paths = [
            'drivers/chromedriver-mac-x64/chromedriver',
            '/usr/local/bin/chromedriver',
            '/opt/homebrew/bin/chromedriver',
        ]
        
        driver_found = False
        
        for driver_path in driver_paths:
            if os.path.exists(driver_path):
                try:
                    self.logger.info(f"Attempting to use ChromeDriver at: {driver_path}")
                    service = ChromeService(executable_path=driver_path)
                    self.driver = webdriver.Chrome(service=service, options=options)
                    self.logger.info(f"✓ Using ChromeDriver from: {driver_path}")
                    driver_found = True
                    break
                except Exception as e:
                    self.logger.info(f"Failed to use {driver_path}: {e}")
                    continue
        
        if not driver_found:
            try:
                self.logger.info("Attempting to use system ChromeDriver...")
                self.driver = webdriver.Chrome(options=options)
                self.logger.info("✓ Using system ChromeDriver")
                driver_found = True
            except Exception as e:
                self.logger.info(f"System ChromeDriver not found: {e}")
        
        if not driver_found:
            try:
                self.logger.info("Attempting to download ChromeDriver...")
                from webdriver_manager.chrome import ChromeDriverManager
                service = ChromeService(ChromeDriverManager().install())
                self.driver = webdriver.Chrome(service=service, options=options)
                self.logger.info("✓ Downloaded and using ChromeDriver")
                driver_found = True
            except Exception as e2:
                self.logger.error(f"Failed to download ChromeDriver: {e2}")
        
        if not driver_found:
            self.logger.error("\n" + "="*60)
            self.logger.error("❌ ChromeDriver not found!")
            self.logger.error("="*60)
            self.logger.error("\nPlease run the setup script first:")
            self.logger.error("  bash setup_chromedriver.sh")
            self.logger.error("\nOr install manually:")
            self.logger.error("  brew install chromedriver")
            self.logger.error("="*60)
            raise Exception("ChromeDriver not found")
        
        # Remove webdriver property
        self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        self.driver.set_page_load_timeout(30)
        self.driver.implicitly_wait(5)
        self.wait = WebDriverWait(self.driver, 20)
        
        self.logger.info("Browser setup completed")
    
    def load_form(self):
        """Load the Google Form"""
        self.logger.info(f"Loading form: {config.FORM_URL}")
        
        try:
            self.driver.get(config.FORM_URL)
            time.sleep(3)
            
            # Take screenshot of initial page
            self.take_screenshot("page_loaded")
            
            # Click on the accordion to expand the form
            self.logger.info("Looking for accordion to expand...")
            try:
                # XPath for the first accordion item (Beacons of Hope Voting – 4th February)
                accordion_xpath = '//summary[@class="wp-block-coblocks-accordion-item__title"][contains(., "Beacons of Hope Voting – 4th February")]'
                
                accordion = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, accordion_xpath))
                )
                
                # Scroll to accordion
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", accordion)
                time.sleep(1)
                
                # Click to expand
                self.logger.info("Clicking accordion to expand form...")
                accordion.click()
                time.sleep(2)
                
                self.logger.info("✓ Accordion expanded")
                self.take_screenshot("accordion_expanded")
                
            except Exception as e:
                self.logger.error(f"Error clicking accordion: {str(e)}")
                self.take_screenshot("accordion_error")
                raise
            
            # Switch to iframe
            self.logger.info("Switching to form iframe...")
            try:
                # Wait for iframe to be present
                iframe_xpath = '//iframe[contains(@src, "1FAIpQLSeefBMYG8trwS0rx-gkC9JNQntJHwxNv1qXxW-v8uEbzGrUzQ")]'
                iframe = self.wait.until(
                    EC.presence_of_element_located((By.XPATH, iframe_xpath))
                )
                
                # Switch to iframe
                self.driver.switch_to.frame(iframe)
                time.sleep(2)
                
                self.logger.info("✓ Switched to form iframe")
                
            except Exception as e:
                self.logger.error(f"Error switching to iframe: {str(e)}")
                self.take_screenshot("iframe_error")
                raise
            
            # Wait for form to load inside iframe
            try:
                self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "form")))
                self.logger.info("✓ Form loaded successfully")
            except TimeoutException:
                self.logger.warning("Form tag not found, but iframe loaded")
            
            # Take screenshot of loaded form
            self.take_screenshot("form_loaded")
            
        except Exception as e:
            self.logger.error(f"Error loading form: {str(e)}")
            self.take_screenshot("form_load_error")
            raise
    
    def fill_text_field_by_aria_label(self, field_name, value, aria_labelledby):
        """Fill a text input field using aria-labelledby attribute"""
        try:
            self.logger.info(f"Filling '{field_name}' with: {value}")
            
            # Build XPath using aria-labelledby
            xpath = f'//input[@aria-labelledby="{aria_labelledby}"]'
            
            element = self.wait.until(
                EC.presence_of_element_located((By.XPATH, xpath))
            )
            
            # Scroll into view
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            time.sleep(0.5)
            
            # Wait for element to be interactable
            self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            
            # Clear and fill
            element.clear()
            time.sleep(0.2)
            element.send_keys(value)
            
            time.sleep(0.3)
            self.logger.info(f"✓ Filled '{field_name}'")
            return True
            
        except Exception as e:
            self.logger.error(f"✗ Error filling '{field_name}': {str(e)}")
            self.take_screenshot(f"error_{field_name.replace(' ', '_')}")
            return False
    
    def select_radio_by_data_value(self, field_name, value):
        """Select a radio button using data-value attribute"""
        try:
            self.logger.info(f"Selecting '{field_name}': {value}")
            
            # Build XPath using data-value
            xpath = f'//div[@data-value="{value}"][@role="radio"]'
            
            element = self.wait.until(
                EC.presence_of_element_located((By.XPATH, xpath))
            )
            
            # Scroll into view
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
            time.sleep(0.5)
            
            # Wait for element to be clickable
            self.wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            
            # Click the radio button
            try:
                element.click()
            except (ElementClickInterceptedException, ElementNotInteractableException):
                # Try JavaScript click if normal click fails
                self.driver.execute_script("arguments[0].click();", element)
            
            time.sleep(0.3)
            self.logger.info(f"✓ Selected '{field_name}'")
            return True
            
        except Exception as e:
            self.logger.error(f"✗ Error selecting '{field_name}': {str(e)}")
            self.take_screenshot(f"error_{field_name.replace(' ', '_')}")
            return False
    
    def fill_form(self, data):
        """Fill the entire form"""
        self.logger.info("\n" + "="*60)
        self.logger.info("Starting form fill process...")
        self.logger.info("="*60 + "\n")
        
        success_count = 0
        total_fields = 11  # Total required fields
        
        # 1. First Name
        if self.fill_text_field_by_aria_label("First Name", data['first_name'], "i1 i4"):
            success_count += 1
        
        # 2. Last Name
        if self.fill_text_field_by_aria_label("Last Name", data['last_name'], "i6 i9"):
            success_count += 1
        
        # 3. Designation
        if self.fill_text_field_by_aria_label("Designation", data['designation'], "i11 i14"):
            success_count += 1
        
        # 4. Email Address
        if self.fill_text_field_by_aria_label("Email Address", data['email'], "i16 i19"):
            success_count += 1
        
        # 5. Organisation Name
        if self.fill_text_field_by_aria_label("Organisation Name", data['organization_name'], "i21 i24"):
            success_count += 1
        
        # 6. Organisation City
        if self.fill_text_field_by_aria_label("Organisation City", data['organization_city'], "i26 i29"):
            success_count += 1
        
        # 7. Organisation State (Radio button)
        if self.select_radio_by_data_value("Organisation State", data['organization_state']):
            success_count += 1
        
        # 8. Mobile Number
        if self.fill_text_field_by_aria_label("Mobile Number", data['mobile_number'], "i144 i147"):
            success_count += 1
        
        # 9. List of Projects (Radio button) - FIXED PROJECT
        if self.select_radio_by_data_value("List of Projects", data['project_choice']):
            success_count += 1
        
        # 10. Terms & Conditions (Radio button)
        if self.select_radio_by_data_value("Terms & Conditions", data['terms_acceptance']):
            success_count += 1
        
        # 11. Captcha (50+20=?)
        if self.fill_text_field_by_aria_label("Captcha", data['captcha'], "i216 i219"):
            success_count += 1
        
        self.logger.info(f"\n{'='*60}")
        self.logger.info(f"Form Fill Summary: {success_count}/{total_fields} fields filled")
        self.logger.info(f"{'='*60}\n")
        
        # Take screenshot after filling
        self.take_screenshot("form_filled")
        
        return success_count == total_fields
    
    def submit_form(self):
        """Submit the form"""
        try:
            self.logger.info("Submitting form...")
            
            # Take screenshot before submission
            self.take_screenshot("before_submit")
            
            # Find submit button using jsname attribute
            submit_xpath = '//div[@jsname="M2UYVd"][@role="button"]'
            
            submit_button = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, submit_xpath))
            )
            
            # Scroll to submit button
            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_button)
            time.sleep(1)
            
            # Click submit
            try:
                submit_button.click()
            except (ElementClickInterceptedException, ElementNotInteractableException):
                self.driver.execute_script("arguments[0].click();", submit_button)
            
            self.logger.info("Submit button clicked")
            
            # Wait for submission to complete
            time.sleep(3)
            
            # Check for success message
            try:
                success_element = self.wait.until(
                    EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Your response has been recorded') or contains(text(), 'submitted')]"))
                )
                self.logger.info("✓ Form submitted successfully!")
                self.take_screenshot("submit_success")
                return True
            except TimeoutException:
                # Check if we're on a confirmation page
                if "formResponse" in self.driver.current_url:
                    self.logger.info("✓ Form submitted successfully (confirmation page detected)")
                    self.take_screenshot("submit_success")
                    return True
                else:
                    self.logger.warning("Could not confirm submission")
                    self.take_screenshot("submit_uncertain")
                    return False
            
        except Exception as e:
            self.logger.error(f"✗ Error submitting form: {str(e)}")
            self.take_screenshot("submit_error")
            return False
    
    def take_screenshot(self, name):
        """Take a screenshot"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{name}_{timestamp}.png"
            filepath = os.path.join(config.SCREENSHOT_DIR, filename)
            
            self.driver.save_screenshot(filepath)
            self.logger.info(f"📸 Screenshot saved: {filepath}")
            
        except Exception as e:
            self.logger.error(f"Failed to take screenshot: {str(e)}")
    
    def run(self, data=None):
        """Run the complete automation"""
        if data is None:
            data = config.MANUAL_DATA
        
        try:
            self.setup_browser()
            self.load_form()
            
            if self.fill_form(data):
                if self.submit_form():
                    self.logger.info("\n" + "="*60)
                    self.logger.info("✓ AUTOMATION COMPLETED SUCCESSFULLY!")
                    self.logger.info("="*60 + "\n")
                    return True
                else:
                    self.logger.error("\n" + "="*60)
                    self.logger.error("✗ Form submission failed")
                    self.logger.error("="*60 + "\n")
                    return False
            else:
                self.logger.error("\n" + "="*60)
                self.logger.error("✗ Form filling incomplete")
                self.logger.error("="*60 + "\n")
                return False
                
        except Exception as e:
            self.logger.error(f"\n{'='*60}")
            self.logger.error(f"✗ AUTOMATION FAILED: {str(e)}")
            self.logger.error(f"{'='*60}\n")
            return False
        finally:
            if config.CLOSE_BROWSER_ON_COMPLETION:
                time.sleep(3)
                self.close()
            else:
                self.logger.info("\n⚠️  Browser left open for inspection (CLOSE_BROWSER_ON_COMPLETION=False)")
                self.logger.info("Close manually when done.\n")
    
    def close(self):
        """Close the browser"""
        if self.driver:
            try:
                self.driver.quit()
                self.logger.info("Browser closed")
            except Exception as e:
                self.logger.error(f"Error closing browser: {str(e)}")


def main():
    """Main function"""
    print("\n" + "="*60)
    print("BEACONS OF HOPE VOTING - GOOGLE FORMS AUTOMATION")
    print("="*60 + "\n")
    
    # Create automation instance
    automation = GoogleFormsAutomation(headless=False)
    
    try:
        # Run automation
        success = automation.run()
        
        if success:
            print("\n✓ Automation completed successfully!")
            print("Check logs/automation.log for details")
            print("Check screenshots/ folder for screenshots\n")
        else:
            print("\n✗ Automation failed!")
            print("Check logs/automation.log for error details")
            print("Check screenshots/ folder for error screenshots\n")
            sys.exit(1)
    
    except KeyboardInterrupt:
        print("\n\nAutomation interrupted by user")
        automation.close()
    except Exception as e:
        print(f"\nFatal error: {str(e)}")
        automation.close()
        sys.exit(1)


if __name__ == "__main__":
    main()
