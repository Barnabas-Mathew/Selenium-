import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Configure Driver
driver = webdriver.Chrome()
base_url = "http://localhost:5500"

def run_portfolio_tests():
    try:
        # 1. Test Home Page
        print("🔍 Testing Home Page...")
        driver.get(f"{base_url}/index.html")
        WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.TAG_NAME, "h1")))
        assert "Hi, I'm" in driver.page_source
        print("✅ Home Page: PASS")

        # 2. Test Navigation to Contact
        print("🔍 Navigating to Contact Page...")
        contact_link = driver.find_element(By.LINK_TEXT, "Contact")
        contact_link.click()
        
        # 3. Fill Contact Form
        print("🔍 Filling out Contact Form...")
        WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.ID, "contact-form")))
        
        driver.find_element(By.ID, "name-field").send_keys("Selenium Tester")
        driver.find_element(By.ID, "email-field").send_keys("test@automation.com")
        driver.find_element(By.ID, "message-field").send_keys("Testing the portfolio elements.")
        
        # 4. Submit Form
        print("🔍 Submitting Form...")
        driver.find_element(By.ID, "submit-btn").click()

        # 5. Verify Success Message (Crucial Step)
        success_element = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.ID, "success-msg"))
        )
        
        if success_element.is_displayed():
            print("✅ Form Interaction & Success Message: PASS")
            print("\n🎉 ALL TESTS PASSED SUCCESSFULLY!")

    except Exception as e:
        print(f"❌ Test Failed: {e}")
    finally:
        time.sleep(2) # Brief pause to see the result
        driver.quit()

if __name__ == "__main__":
    run_portfolio_tests()