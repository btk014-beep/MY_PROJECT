from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DemoblazePage:
    def __init__(self, driver):
        self.driver = driver
        # לוקייטורים ללוגין ורישום
        self.LOGIN_MENU_BUTTON = (By.ID, "login2")
        self.LOGIN_USERNAME = (By.ID, "loginusername")
        self.LOGIN_PASSWORD = (By.ID, "loginpassword")
        self.LOGIN_SUBMIT = (By.XPATH, "//button[text()='Log in']")

        # לוקייטורים לקטגוריות ומוצרים
        self.PRODUCT_LINKS = (By.CLASS_NAME, "hrefch")
        self.ADD_TO_CART_BUTTON = (By.XPATH, "//a[text()='Add to cart']")

        # לוקייטורים לעגלה
        self.NAV_CART = (By.ID, "cartur")
        self.CART_ITEMS = (By.XPATH, "//tbody[@id='tbodyid']/tr")

    def navigate_to_store(self):
        self.driver.get("https://demoblaze.com")

    def login(self, username, password):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.LOGIN_MENU_BUTTON)).click()
        username_field = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.LOGIN_USERNAME))
        username_field.clear()
        username_field.send_keys(username)
        self.driver.find_element(*self.LOGIN_PASSWORD).send_keys(password)
        self.driver.find_element(*self.LOGIN_SUBMIT).click()

    def select_product_by_index(self, index):
        WebDriverWait(self.driver, 10).until(EC.presence_of_all_elements_located(self.PRODUCT_LINKS))
        products = self.driver.find_elements(*self.PRODUCT_LINKS)
        target_product = products[index % len(products)]
        product_name = target_product.text
        target_product.click()
        return product_name

    def click_add_to_cart(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.ADD_TO_CART_BUTTON)).click()
        WebDriverWait(self.driver, 10).until(EC.alert_is_present())
        alert = self.driver.switch_to.alert
        alert_text = alert.text
        alert.accept()
        return alert_text

    def open_cart_page(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.NAV_CART)).click()
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((By.ID, "tbodyid")))
