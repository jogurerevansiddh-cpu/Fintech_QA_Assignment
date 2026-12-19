import pytest
import os
from datetime import datetime
from appium import webdriver
from appium.options.android import UiAutomator2Options


@pytest.fixture
def driver():

    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = "Android Emulator"
    options.udid = "emulator-5554"
    options.app_package = "com.saucelabs.mydemoapp.android"
    options.app_activity = (
        "com.saucelabs.mydemoapp.android.view.activities.SplashActivity"
    )
    options.no_reset = False

    mobile_driver = webdriver.Remote(
        "http://127.0.0.1:4723",
        options=options
    )

    yield mobile_driver

    mobile_driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        mobile_driver = item.funcargs.get("driver")

        if mobile_driver:
            os.makedirs("Screenshots", exist_ok=True)

            filename = (
                f"Screenshots/{item.name}_"
                f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            )

            mobile_driver.save_screenshot(filename)
            print(f"\nFailure screenshot saved: {filename}")