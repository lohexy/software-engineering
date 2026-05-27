from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


def test_login_ukrspeak():
    print("Запуск автотесту: Авторизація")
    driver = webdriver.Chrome()

    try:
        # Відкриваємо сторінку
        driver.get("http://localhost:8000/login")

        # Знаходимо елементи на сторінці
        email_field = driver.find_element(By.ID, "email")
        password_field = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.ID, "btn-login")

        # Вводимо тестові дані
        email_field.send_keys("student@ukrspeak.com")
        password_field.send_keys("TestPass123")

        # Клікаємо увійти
        login_button.click()
        time.sleep(2)  # Чекаємо завантаження

        # Перевірка (Assert)я
        profile_header = driver.find_element(By.ID, "user-profile")
        assert "student" in profile_header.text.lower()
        print("Тест пройдено успішно: Користувач авторизований.")

    except Exception as e:
        print(f"Тест провалено. Помилка: {e}")
    finally:
        driver.quit()


if __name__ == "__main__":
    test_login_ukrspeak()