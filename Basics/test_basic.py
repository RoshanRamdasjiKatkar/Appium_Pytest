import os
import time
import base64
from datetime import datetime
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy

def test_videorecord():

    folder_path = r"C:\Users\Admin\Desktop\screenshots"
    os.makedirs(folder_path, exist_ok=True)

    name = datetime.now().strftime("%Y%m%d_%H%M%S")

    desired_cap = {
        "deviceName": "ZA2232VDBR",
        "platformName": "Android",
        "automationName": "UiAutomator2",
        "platformVersion": "16",
        "appPackage": "com.legrand.homecontrol",
        "appActivity": "com.netatmo.legrand.homecontent.MainActivity"
    }

    driver = webdriver.Remote(
        'http://127.0.0.1:4723',
        options=UiAutomator2Options().load_capabilities(desired_cap)
    )

    driver.start_recording_screen()

    time.sleep(5)

    sign_button = driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='Sign in']")
    sign_button.click()

    time.sleep(3)

    driver.save_screenshot(os.path.join(folder_path, f"step1_{name}.png"))

    # ⚠️ WAIT before finding login button
    time.sleep(5)

    login_button = driver.find_element(AppiumBy.XPATH, "//android.widget.Button[@text='Log in']")
    login_button.click()

    time.sleep(5)

    video = driver.stop_recording_screen()

    with open(os.path.join(folder_path, f"video_{name}.mp4"), "wb") as f:
        f.write(base64.b64decode(video))