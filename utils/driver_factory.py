from appium import webdriver
from appium.options.android import UiAutomator2Options
from utils.config_reader import get_config


class DriverFactory:

    @staticmethod
    def get_driver():
        config = get_config()

        caps = {
            "platformName": config["platformName"],
            "automationName": config["automationName"],
            "deviceName": config["deviceName"],
            "platformVersion": config["platformVersion"],
            "appPackage": config["appPackage"],
            "appActivity": config["appActivity"]
        }

        driver = webdriver.Remote(
            config["server"],
            options=UiAutomator2Options().load_capabilities(caps)
        )

        return driver