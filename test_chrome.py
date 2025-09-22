#!/usr/bin/env python3
"""
Quick test to verify ChromeDriver setup
"""
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager, ChromeType

def test_chrome_setup():
    try:
        print("Testing ChromeDriver setup...")
        options = Options()
        options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')

        service = Service(ChromeDriverManager(chrome_type=ChromeType.GOOGLE).install())
        driver = webdriver.Chrome(service=service, options=options)

        driver.get("https://www.google.com")
        title = driver.title
        driver.quit()

        print(f"✅ Success! Page title: {title}")
        return True

    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

if __name__ == "__main__":
    test_chrome_setup()