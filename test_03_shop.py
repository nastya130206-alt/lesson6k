import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_checkout_flow_fixed():
    # Настройка Firefox
    options = FirefoxOptions()
    # options.add_argument("--headless")  # пока не включай headless, чтобы видеть процесс

    service = Service(GeckoDriverManager().install())
    driver = webdriver.Firefox(service=service, options=options)
    wait = WebDriverWait(driver, 20)

    try:
        # 1. Открываем страницу логина
        driver.get("https://www.saucedemo.com/")

        # 2. Авторизуемся
        username_input = wait.until(EC.visibility_of_element_located((By.ID, "user-name")))
        password_input = driver.find_element(By.ID, "password")
        login_btn = driver.find_element(By.ID, "login-button")

        username_input.send_keys("standard_user")
        password_input.send_keys("secret_sauce")
        login_btn.click()

        # 3. Проверяем, что мы на странице товаров
        wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list")))

        # 4. Добавляем товары в корзину
        products_to_add = [
            "Sauce Labs Backpack",
            "Sauce Labs Bolt T-Shirt",
            "Sauce Labs Onesie"
        ]

        product_names = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item_name")))
        add_buttons = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "btn_inventory")))

        for i, name_element in enumerate(product_names):
            product_name = name_element.text
            if product_name in products_to_add:
                add_buttons[i].click()

        # 5. Переходим в корзину
        cart_link = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link")))
        cart_link.click()

        # 6. Нажимаем Checkout
        checkout_btn = wait.until(EC.element_to_be_clickable((By.ID, "checkout")))
        checkout_btn.click()

        # 7. Заполняем форму
        first_name_input = wait.until(EC.visibility_of_element_located((By.ID, "first-name")))
        last_name_input = driver.find_element(By.ID, "last-name")
        postal_code_input = driver.find_element(By.ID, "postal-code")

        first_name_input.send_keys("Ivan")
        last_name_input.send_keys("Ivanov")
        postal_code_input.send_keys("12345")

        # 8. Нажимаем Continue
        continue_btn = wait.until(EC.element_to_be_clickable((By.ID, "continue")))
        continue_btn.click()

        # 9. Проверяем итоговую сумму (ИСПРАВЛЕННАЯ ПРОВЕРКА)
        total_element = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "summary_total_label")))
        total_text = total_element.text

        expected_total = "Total: $58.29"
        # Используем строгое сравнение вместо проверки вхождения подстроки
        assert total_text == expected_total, f"Ошибка: ожидалось '{expected_total}', но получено '{total_text}'"

    except Exception as e:
        driver.save_screenshot("checkout_error.png")
        raise e
    finally:
        driver.quit()

 #коммит для Pull Reguest