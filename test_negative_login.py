
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_locked_user_login(driver):

    wait = WebDriverWait(driver, 25)

    # Step 1: Open side menu
    menu_button = wait.until(
        EC.element_to_be_clickable((
            AppiumBy.ID,
            "com.saucelabs.mydemoapp.android:id/menuIV"
        ))
    )
    menu_button.click()

    # Step 2: Click Login from menu
    login_menu = wait.until(
        EC.element_to_be_clickable((
            AppiumBy.XPATH,
            "//*[@text='Log In' or @content-desc='Login Menu Item']"
        ))
    )
    login_menu.click()

    # Step 3: Enter locked user credentials
    username = wait.until(
        EC.visibility_of_element_located((
            AppiumBy.ID,
            "com.saucelabs.mydemoapp.android:id/nameET"
        ))
    )
    username.send_keys("alice@example.com")

    password = wait.until(
        EC.visibility_of_element_located((
            AppiumBy.ID,
            "com.saucelabs.mydemoapp.android:id/passwordET"
        ))
    )
    password.send_keys("10203040")

    # Step 4: Hide keyboard
    try:
        driver.hide_keyboard()
    except Exception:
        pass

    # Step 5: Click Login
    login_button = wait.until(
        EC.element_to_be_clickable((
            AppiumBy.ID,
            "com.saucelabs.mydemoapp.android:id/loginBtn"
        ))
    )
    login_button.click()

    # Step 6: Verify locked user error
    error = wait.until(
        EC.visibility_of_element_located((
            AppiumBy.XPATH,
            "//*[contains(@text,'locked out')]"
        ))
    )

    assert error.is_displayed()
    assert "locked out" in error.text.lower()

    print(f"Locked user error verified: {error.text}")
    print("Negative Login Test Passed!")
