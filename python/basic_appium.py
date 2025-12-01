import unittest
import sys
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import sleep

class SimpleAndroidTests(unittest.TestCase):

    def setUp(self):
        self.udid = sys.argv[1]
        self.url = sys.argv[2]

        caps = {
            "udid": self.udid,
            "appium:deviceName": "HS Device",
            "automationName": "uiautomator2",
            "platformName": "android",
            "appPackage": "com.android.settings",
            "appActivity": "com.android.settings.Settings",
            "headspin:waitForAvailableTimeout": 120,
            "headspin:capture.video": True,
            "newCommandTimeout": 60,
            "autoLaunch": True,
            "noReset": True
        }

        options = UiAutomator2Options().load_capabilities(caps)
        self.driver = webdriver.Remote(self.url, options=options)
        self.session_id = self.driver.session_id
        self.wait = WebDriverWait(self.driver, 30)
        print("Device connected")

    def tearDown(self):
        session_url = f"https://ui.headspin.io/sessions/{self.session_id}/waterfall"
        print("Session URL:", session_url)

        self.driver.execute_script('headspin:quitSession', {
            "status": self.status
        })

    def test_open_settings(self):
        self.driver.activate_app("com.android.settings")
        self.status = "Failed launch"
        sleep(5)

        try:
            connections = self.wait.until(
                EC.presence_of_element_located(
                    (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Connections")')
                )
            )
        except:
            connections = self.wait.until(
                EC.presence_of_element_located(
                    (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("Network")')
                )
            )

        connections.click()
        self.status = "Failed open connections"
        print("Opened connections")

        wifi_button = self.wait.until(
            EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "Wi-Fi"))
        )
        wifi_button.click()
        print("Opened Wi-Fi settings")
        sleep(2)

        wifi_button.click()
        print("Toggled Wi-Fi")
        sleep(2)

        wifi_button.click()
        print("Toggled Wi-Fi again")

        self.status = "Passed"
        print("Test completed")
        sleep(3)

if __name__ == "__main__":
    suite = unittest.TestLoader().loadTestsFromTestCase(SimpleAndroidTests)
    unittest.TextTestRunner(verbosity=1).run(suite)
