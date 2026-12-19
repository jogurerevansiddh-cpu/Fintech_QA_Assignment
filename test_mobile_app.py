
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_mobile_app():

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

        # Step 1: Verify Products screen
        product_title = wait.until(
            EC.visibility_of_element_located(
                (AppiumBy.ID,
                 "com.saucelabs.mydemoapp.android:id/titleTV")
            )
        )

        assert product_title.is_displayed()
        print("Product screen displayed successfully!")

                # Step 2: Open first product (click product image)
        first_product = wait.until(
            EC.element_to_be_clickable(
                (AppiumBy.ID,
                 "com.saucelabs.mydemoapp.android:id/productIV")
            )
        )
        first_product.click()

        # Step 3: Scroll down to Add to cart button and click
        add_to_cart = wait.until(
            EC.element_to_be_clickable(
                (
                    AppiumBy.ANDROID_UIAUTOMATOR,
                    'new UiScrollable(new UiSelector().scrollable(true))'
                    '.scrollIntoView(new UiSelector().resourceId('
                    '"com.saucelabs.mydemoapp.android:id/cartBt"))'
                )
            )
        )
        add_to_cart.click()

        # Step 4: Open cart
        cart_button = wait.until(
            EC.element_to_be_clickable(
                (AppiumBy.ACCESSIBILITY_ID, "View cart")
            )
        )
        cart_button.click()

        # Step 5: Verify Cart Product Name
        cart_product = wait.until(
            EC.visibility_of_element_located(
                (AppiumBy.ID,
                 "com.saucelabs.mydemoapp.android:id/titleTV")
            )
        )

        assert cart_product.text == "Sauce Labs Backpack"

        # Step 6: Verify Product Price
        cart_price = wait.until(
            EC.visibility_of_element_located(
                (AppiumBy.ID,
                 "com.saucelabs.mydemoapp.android:id/priceTV")
            )
        )

        assert cart_price.text.strip() == "$ 29.99"

        print("Cart Product Name Verified!")
        print("Cart Product Price Verified!")
        print("Mobile App Test Passed!")

    except Exception:
        driver.save_screenshot("Screenshots/mobile_test_failure.png")
        raise

    finally:
        driver.quit()
