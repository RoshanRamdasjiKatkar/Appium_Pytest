from appium.webdriver.common.appiumby import AppiumBy


class HomePage:

    HOME_TITLE = (AppiumBy.XPATH, "//android.widget.TextView[@text='Home']")

    def __init__(self, driver):
        self.driver = driver

    def is_home_displayed(self):
        return self.driver.find_element(*self.HOME_TITLE).is_displayed()