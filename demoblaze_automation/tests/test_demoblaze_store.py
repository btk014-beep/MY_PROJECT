import pytest
import time
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.demoblaze_page import DemoblazePage


# ===========================================================================
# FEATURE 1: User Authentication (ניהול משתמשים)
# ===========================================================================

@allure.feature("User Authentication")
@allure.story("Negative Registration")
@pytest.mark.auth
def test_signup_missing_fields(driver):
    page = DemoblazePage(driver)
    page.navigate_to_store()
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, "signin2"))).click()
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Sign up']"))).click()

    WebDriverWait(driver, 5).until(EC.alert_is_present())
    alert = driver.switch_to.alert
    assert "Please fill out Username and Password." in alert.text
    alert.accept()


@allure.feature("User Authentication")
@allure.story("Negative Login")
@pytest.mark.auth
def test_login_invalid_password(driver):
    page = DemoblazePage(driver)
    page.navigate_to_store()
    page.login("test", "this_is_a_wrong_password_123")

    WebDriverWait(driver, 5).until(EC.alert_is_present())
    alert = driver.switch_to.alert
    assert "Wrong password." in alert.text
    alert.accept()


@allure.feature("User Authentication")
@allure.story("Positive Login")
@pytest.mark.auth
def test_login_successful_flow(driver):
    page = DemoblazePage(driver)
    page.navigate_to_store()
    page.login("test", "test")

    welcome_el = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "nameofuser"))
    )
    assert "Welcome test" in welcome_el.text


# ===========================================================================
# FEATURE 2: Shopping Cart Operations (עגלת קניות)
# ===========================================================================

@allure.feature("Shopping Cart")
@allure.story("Add Item to Cart")
@pytest.mark.cart
def test_add_first_product_to_cart(driver):
    page = DemoblazePage(driver)
    page.navigate_to_store()
    page.select_product_by_index(0)
    alert_text = page.click_add_to_cart()
    assert "Product added" in alert_text


@allure.feature("Shopping Cart")
@allure.story("Cart Persistence")
@pytest.mark.cart
def test_verify_product_appears_in_cart_table(driver):
    page = DemoblazePage(driver)
    page.navigate_to_store()
    page.select_product_by_index(0)
    page.click_add_to_cart()
    page.open_cart_page()
    cart_rows = driver.find_elements(*page.CART_ITEMS)
    assert len(cart_rows) > 0


@allure.feature("Shopping Cart")
@allure.story("Delete Item")
@pytest.mark.cart
def test_delete_item_from_cart(driver):
    page = DemoblazePage(driver)
    page.navigate_to_store()
    page.select_product_by_index(0)
    page.click_add_to_cart()
    page.open_cart_page()

    delete_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[text()='Delete']"))
    )
    delete_btn.click()
    time.sleep(1.5)
    cart_rows = driver.find_elements(*page.CART_ITEMS)
    assert len(cart_rows) == 0


# ===========================================================================
# FEATURE 3: Store Navigation & Catalog Filters (ניווט וסינון)
# ===========================================================================

@allure.feature("Catalog Navigation")
@allure.story("Filter Categories")
@pytest.mark.navigation
def test_filter_by_laptops_category(driver):
    page = DemoblazePage(driver)
    page.navigate_to_store()

    laptops_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[text()='Laptops']"))
    )
    laptops_btn.click()
    time.sleep(1.5)
    first_product_text = driver.find_element(*page.PRODUCT_LINKS).text
    assert "Sony vaio" in first_product_text or "MacBook" in first_product_text or "Dell" in first_product_text


@allure.feature("Catalog Navigation")
@allure.story("Filter Categories")
@pytest.mark.navigation
def test_filter_by_monitors_category(driver):
    page = DemoblazePage(driver)
    page.navigate_to_store()

    monitors_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[text()='Monitors']"))
    )
    monitors_btn.click()
    time.sleep(1.5)
    products_text = driver.find_element(*page.PRODUCT_LINKS).text
    assert "Apple Monitor" in products_text or "ASUS" in products_text


@allure.feature("Catalog Navigation")
@allure.story("Logo Navigation")
@pytest.mark.navigation
def test_logo_redirects_to_homepage(driver):
    page = DemoblazePage(driver)
    page.navigate_to_store()
    page.open_cart_page()

    logo_btn = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, "nava")))
    logo_btn.click()
    assert "index.html" in driver.current_url


# ===========================================================================
# FEATURE 4: Checkout & Order Placement (רכישה ותשלום)
# ===========================================================================

@allure.feature("Order Checkout")
@allure.story("Order Dialog Validation")
@pytest.mark.checkout
def test_open_place_order_modal(driver):
    page = DemoblazePage(driver)
    page.navigate_to_store()
    page.select_product_by_index(0)
    page.click_add_to_cart()
    page.open_cart_page()

    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Place Order']"))).click()
    modal_title = WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.ID, "orderModalLabel")))
    assert "Place order" in modal_title.text


@allure.feature("Order Checkout")
@allure.story("Negative Checkout Form")
@pytest.mark.checkout
def test_submit_order_empty_fields_validation(driver):
    page = DemoblazePage(driver)
    page.navigate_to_store()
    page.open_cart_page()
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Place Order']"))).click()
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Purchase']"))).click()

    WebDriverWait(driver, 5).until(EC.alert_is_present())
    alert = driver.switch_to.alert
    assert "Please fill out Name and Creditcard." in alert.text
    alert.accept()


@allure.feature("Order Checkout")
@allure.story("Positive Checkout Success")
@pytest.mark.checkout
def test_successful_purchase_workflow(driver):
    page = DemoblazePage(driver)
    page.navigate_to_store()
    page.select_product_by_index(0)
    page.click_add_to_cart()
    page.open_cart_page()
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Place Order']"))).click()

    WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.ID, "name"))).send_keys("Israel Israeli")
    driver.find_element(By.ID, "card").send_keys("1234567890123456")
    driver.find_element(By.XPATH, "//button[text()='Purchase']").click()

    success_title = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//h2[text()='Thank you for your purchase!']"))
    )
    assert success_title.is_displayed()
