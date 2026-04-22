from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
import time

desired_cap = {
    "deviceName": "ZA2232VDBR",
    "platformName": "Android",
    "automationName": "UiAutomator2",
    "platformVersion": "16",
    "appPackage": "com.legrand.homecontrol",
    "appActivity": "com.netatmo.legrand.homecontent.MainActivity"
}

driver = webdriver.Remote('http://127.0.0.1:4723',options=UiAutomator2Options().load_capabilities(desired_cap))

time.sleep(5)   # app load hone do

# ✅ Step 1: Sign In
sign_button = driver.find_element(AppiumBy.XPATH, "//android.widget.TextView[@text='Sign in']")
sign_button.click()

time.sleep(3)

# ✅ Step 2: Popup handle (optional)
try:
    no_thanks = driver.find_element(AppiumBy.ID, "android:id/autofill_dialog_no")
    no_thanks.click()
except:
    pass

time.sleep(3)

# ✅ Step 3: Email
email_enter = driver.find_element(AppiumBy.ID,"com.legrand.homecontrol:id/sign_in_view_email_text")
email_enter.send_keys("legrandthaneqa1+1@gmail.com")

time.sleep(2)

# ✅ Step 4: Password
password_enter = driver.find_element(AppiumBy.ID,"com.legrand.homecontrol:id/sign_in_view_password_text")
password_enter.send_keys("Legrandqa@12")
time.sleep(2)

driver.back()

# ✅ Step 5: Login
login_button = driver.find_element(AppiumBy.XPATH, "//android.widget.Button[@text='Log in']")
login_button.click()

time.sleep(5)