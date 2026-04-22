from appium import webdriver
from appium.options.android import UiAutomator2Options
import time

desired_cap = dict(
    deviceName="ZA2232VDBR",
    platformName='Android',
    automationName='UiAutomator2',
    platformVersion='16', # Version is usually best passed as a string
    app=r'C:\Users\Admin\Desktop\STUDY\pytest appium notes\app\app\Android\Android-NativeDemoApp-0.4.0.apk'
)

# You defined the variable as 'capabilities_option'
capabilities_option = UiAutomator2Options().load_capabilities(desired_cap)

# FIX: Pass the actual variable (no quotes) and use the correct name
# Also: If this IP fails, try 'http://127.0.0.1:4723'
driver = webdriver.Remote('http://127.0.0.1:4723', options=capabilities_option)

time.sleep(5)

driver.quit()