import os
import base64
from datetime import datetime
from appium import webdriver
from appium.options.android import UiAutomator2Options


def test_trace_capture():

    # Folder
    folder = "trace"
    os.makedirs(folder, exist_ok=True)

    # Time
    name = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Appium capabilities
    caps = {
        "platformName": "Android",
        "automationName": "UiAutomator2",
        "deviceName": "10.221.65.224:5555",
        "appPackage": "com.legrand.homecontrol",
        "appActivity": "com.netatmo.legrand.homecontent.MainActivity"
    }

    driver = webdriver.Remote(
        "http://127.0.0.1:4723",
        options=UiAutomator2Options().load_capabilities(caps)
    )

    try:
        # Start video
        driver.start_recording_screen()

        # Take screenshot
        driver.save_screenshot(f"{folder}/screen_{name}.png")

        # Save page source
        with open(f"{folder}/source_{name}.xml", "w", encoding="utf-8") as f:
            f.write(driver.page_source)

        # Stop video and save
        video = driver.stop_recording_screen()

        with open(f"{folder}/video_{name}.mp4", "wb") as f:
            f.write(base64.b64decode(video))

        print("Saved screenshot, XML and video in trace folder")

    finally:
        driver.quit()