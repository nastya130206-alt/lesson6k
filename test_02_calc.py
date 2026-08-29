import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_slow_calculator():
    # 1. Инициализация драйвера
    driver = webdriver.Chrome()
    driver.maximize_window()
    
    try:
        driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")
        wait = WebDriverWait(driver, 60)

        # 2. Ввод значения 45 в поле задержки
        delay_input = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "#delay")))
        delay_input.clear()
        delay_input.send_keys("45")
        print("✅ Значение 45 введено в поле задержки.")

        # 3. Нажатие кнопок: 7, +, 8, =
        # Используем XPath по тексту внутри span
        
        btn_7 = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='7']")))
        btn_7.click()
        
        btn_plus = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='+']")))
        btn_plus.click()
        
        btn_8 = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='8']")))
        btn_8.click()
        
        btn_equals = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='=']")))
        btn_equals.click()
        
        # ИСПРАВЛЕНИЕ ЗДЕСЬ: строка ниже гарантированно корректна
        print("✅ Последовательность нажатий 7 + 8 = выполнена.")

        # 4. Проверка результата
        # Ждем появления текста "15" в элементе с классом "screen"
        wait.until(EC.text_to_be_present_in_element((By.CLASS_NAME, "screen"), "15"))
        
        # Теперь безопасно получаем текст элемента
        screen_element = driver.find_element(By.CLASS_NAME, "screen")
        actual_result = screen_element.text
        
        assert actual_result == "15", f"Ожидался результат 15, но получен: {actual_result}"
        print(f"✅ Проверка пройдена! Результат: {actual_result}")

    except Exception as e:
        driver.save_screenshot("calc_error.png")
        raise e
    finally:
        driver.quit()

 #коммит для Pull Reguest