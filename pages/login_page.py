from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    SIGN_IN = (AppiumBy.XPATH, "//android.widget.TextView[@text='Sign in']")
    EMAIL = (AppiumBy.ID, "com.legrand.homecontrol:id/sign_in_view_email_text")
    PASSWORD = (AppiumBy.ID, "com.legrand.homecontrol:id/sign_in_view_password_text")
    LOGIN_BUTTON = (AppiumBy.XPATH, "//android.widget.Button[@text='Log in']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def click_sign_in(self):
        self.wait.until(EC.element_to_be_clickable(self.SIGN_IN)).click()

    def enter_email(self, email):
        self.wait.until(EC.presence_of_element_located(self.EMAIL)).send_keys(email)

    def enter_password(self, password):
        self.wait.until(EC.presence_of_element_located(self.PASSWORD)).send_keys(password)

    def click_login(self):
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()

    def login(self, email, password):
        self.click_sign_in()
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()