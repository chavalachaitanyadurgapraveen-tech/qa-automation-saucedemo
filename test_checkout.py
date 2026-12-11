from selenium.webdriver.common.by import By

def test_add_to_cart_and_checkout(driver):
    # Login
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    # Add to Cart
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    # Checkout
    driver.find_element(By.ID, "checkout").click()
    driver.find_element(By.ID, "first-name").send_keys("Praveen")
    driver.find_element(By.ID, "last-name").send_keys("Test")
    driver.find_element(By.ID, "postal-code").send_keys("522001")
    driver.find_element(By.ID, "continue").click()
    driver.find_element(By.ID, "finish").click()

    # Verify
    msg = driver.find_element(By.CLASS_NAME, "complete-header").text
    assert "Thank you" in msg
