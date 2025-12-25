from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import random
import os
from dotenv import load_dotenv
load_dotenv()

USERNAME = os.getenv("INSTAUSERNAME")
PASSWORD = os.getenv("INSTAPASSWORD")
ACCOUNT = os.getenv("ACCOUNT")


class InstaFollower:
    def __init__(self):
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=chrome_options)
        self.wait = WebDriverWait(self.driver, 15)

    def login(self):
        self.driver.get("https://www.instagram.com/accounts/login/")

        # Cookies
        try:
            decline = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Decline')]"))
            )
            decline.click()
        except:
            pass

        username_input = self.wait.until(
            EC.presence_of_element_located((By.NAME, "username"))
        )
        password_input = self.driver.find_element(By.NAME, "password")

        username_input.send_keys(USERNAME)
        password_input.send_keys(PASSWORD)
        password_input.send_keys(Keys.ENTER)

        # Save login info
        try:
            not_now = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Not Now')]"))
            )
            not_now.click()
        except:
            pass

        # Notifications
        try:
            not_now = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Not Now')]"))
            )
            not_now.click()
        except:
            pass

        # OK popup
        try:
            ok_btn = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='OK']"))
            )
            ok_btn.click()
        except:
            pass

    def find_followers(self, scrolls=10):
        # Go to profile
        self.driver.get(f"https://www.instagram.com/{ACCOUNT}/")

        # Click followers link
        followers_link = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//a[contains(@href, '/followers')]")
            )
        )
        followers_link.click()

        # Wait for modal
        self.wait.until(
            EC.presence_of_element_located((By.XPATH, "//div[@role='dialog']"))
        )

        # Scroll safely
        for _ in range(scrolls):
            self.driver.execute_script("""
                const dialog = document.querySelector('div[role="dialog"]');
                const scrollBox = [...dialog.querySelectorAll('div')]
                    .find(el => el.scrollHeight > el.clientHeight);

                if (scrollBox) {
                    scrollBox.scrollTop = scrollBox.scrollHeight;
                }
            """)
            time.sleep(random.uniform(1.5, 2.5))


    def follow(self):
        buttons = self.driver.find_elements(By.CSS_SELECTOR, "._aano button")

        for button in buttons:
            try:
                button.click()
                time.sleep(random.uniform(2.5, 5.5))
            except ElementClickInterceptedException:
                try:
                    cancel = self.driver.find_element(
                        By.XPATH, "//button[contains(text(),'Cancel')]"
                    )
                    cancel.click()
                except:
                    pass


bot = InstaFollower()
bot.login()
bot.find_followers()
bot.follow()
