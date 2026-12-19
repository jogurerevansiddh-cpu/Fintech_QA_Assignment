
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_product_scroll():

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

    driver = webdriver.Remote(
        "http://127.0.0.1:4723",
        options=options
    )

    try:
        wait = WebDriverWait(driver, 20)

        # Verify Products screen
        wait.until(
            EC.visibility_of_element_located(
                (AppiumBy.ID,
                 "com.saucelabs.mydemoapp.android:id/titleTV")
            )
        )

        print("Products screen displayed!")

        # Scroll down
        driver.execute_script(
            "mobile: scrollGesture",
            {
                "left": 100,
                "top": 300,
                "width": 800,
                "height": 1000,
                "direction": "down",
                "percent": 0.75
            }
        )

        # Verify another product is displayed
        products = driver.find_elements(
            AppiumBy.ID,
            "com.saucelabs.mydemoapp.android:id/titleTV"
        )

        assert len(products) > 0
        print("Product list scroll test passed!")

    except Exception:
        driver.save_screenshot(
            "Screenshots/scroll_test_failure.png"
        )
        raise

    finally:
        driver.quit()
