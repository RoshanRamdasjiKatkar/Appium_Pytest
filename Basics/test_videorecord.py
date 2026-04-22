import os
import time
import base64
from datetime import datetime
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_videorecord():

    folder_path = r"C:\Users\Admin\Desktop\STUDY\Appium_Pytest\screenshots"
    os.makedirs(folder_path, exist_ok=True)

    name = datetime.now().strftime("%Y%m%d_%H%M%S")

    desired_cap = {
        "deviceName": "ZA2232VDBR",
        "platformName": "Android",
        "automationName": "UiAutomator2",
        "platformVersion": "16",
        "appPackage": "com.legrand.homecontrol",
        "appActivity": "com.netatmo.legrand.homecontent.MainActivity",
        "newCommandTimeout": 300   # 🔥 IMPORTANT (socket fix)
    }

    driver = webdriver.Remote("http://127.0.0.1:4723",options=UiAutomator2Options().load_capabilities(desired_cap)
    )

    wait = WebDriverWait(driver, 15)

    # 🎥 Start Video
    driver.start_recording_screen()

    sign_button = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH, "//android.widget.TextView[@text='Sign in']")))
    sign_button.click()
    driver.save_screenshot(os.path.join(folder_path, f"step1_{name}.png"))

    try:
        no_thanks = wait.until(EC.element_to_be_clickable((AppiumBy.ID, "android:id/autofill_dialog_no")))
        no_thanks.click()
    except:
        pass
    driver.save_screenshot(os.path.join(folder_path, f"step2_{name}.png"))

    email_enter = wait.until(EC.presence_of_element_located((AppiumBy.ID, "com.legrand.homecontrol:id/sign_in_view_email_text")))
    email_enter.send_keys("legrandthaneqa1+1@gmail.com")

    password_enter = driver.find_element(AppiumBy.ID,"com.legrand.homecontrol:id/sign_in_view_password_text")
    password_enter.send_keys("Legrandqa@12")
    # driver.back()
    driver.save_screenshot(os.path.join(folder_path, f"step3_{name}.png"))

    login_button = wait.until(EC.element_to_be_clickable((AppiumBy.XPATH, "//android.widget.Button[@text='Log in']")))
    login_button.click()
    driver.save_screenshot(os.path.join(folder_path, f"final_{name}.png"))

    video = driver.stop_recording_screen()
    video_path = os.path.join(folder_path, f"video_{name}.mp4")

    with open(video_path, "wb") as f:
        f.write(base64.b64decode(video))

    driver.quit()