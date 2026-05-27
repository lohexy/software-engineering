import threading


class ConfigManager:
    # Приватна змінна для зберігання єдиного екземпляра
    _instance = None
    # Об'єкт блокування для забезпечення потокобезпечності
    _lock = threading.Lock()

    # Реалізація Singleton з подвійною перевіркою
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super(ConfigManager, cls).__new__(cls)
                    # Лінива ініціалізація
                    cls._instance._initialize()
        return cls._instance

    #Цей метод імітує зчитування файлу конфігурації (наприклад, JSON або .env).
    def _initialize(self):
        print("Ініціалізація та завантаження налаштувань")
        self.settings = {
            "theme": "dark",
            "language": "uk",
            "max_connections": 5
        }

    def get_setting(self, key):
        return self.settings.get(key, "Не знайдено")

    def set_setting(self, key, value):
        self.settings[key] = value


# Демонстрація використання
if __name__ == "__main__":
    print("Створення першого об'єкта")
    config1 = ConfigManager()

    print("\nСтворення другого об'єкта")
    config2 = ConfigManager()

    print("\nПеревірка")
    print(f"config1 та config2 це один і той самий об'єкт? -> {config1 is config2}")

    config1.set_setting("theme", "light")

    print(f"Тема з config2: {config2.get_setting('theme')}")