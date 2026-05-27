from abc import ABC, abstractmethod

#Інтерфейси
class IPlayable(ABC):
    """Інтерфейс для елементів контенту, які мають аудіо-супровід."""

    @abstractmethod
    def play_audio(self):
        pass

# Абстракція (Виділення ключових аспектів)
class LearningItem(ABC):
    """Базовий абстрактний клас для будь-якого навчального матеріалу."""

    def __init__(self, title: str):
        self.title = title

    @abstractmethod
    def display_content(self):
        """Абстрактний метод, який кожен спадкоємець має реалізувати по-своєму."""
        pass


# Створення основних класів (Наслідування)

class Flashcard(LearningItem, IPlayable):
    """ Клас Flashcard , що використовує множинне наслідування: наслідує LearningItem та реалізує IPlayable."""

    def __init__(self, title: str, word: str, translation: str):
        super().__init__(title)
        self.word = word
        self.translation = translation

    def display_content(self):
        print(f"[Картка: {self.title}] {self.word} - {self.translation}")

    def play_audio(self):
        print(f"🔊 Грає аудіо: Вимова слова '{self.word}'")

# Інкапсуляція (Захист даних)
class User:
    """
    Базовий клас користувача.
    """

    def __init__(self, username: str):
        self._username = username
        # Приватне поле
        # Прямий доступ ззовні заборонено
        self.__experience_points = 0

    @property
    def username(self) -> str:
        """Властивість (getter) для безпечного читання імені."""
        return self._username

    def add_experience(self, points: int):
        """Публічний метод для безпечної зміни приватного стану."""
        if points > 0:
            self.__experience_points += points
            print(f"{self.username} отримує {points} XP. Загалом: {self.__experience_points} XP.")


# Наслідування (Спеціалізований клас)
class PremiumUser(User):
    """Клас преміум-користувача, який розширює базового User."""

    def __init__(self, username: str):
        super().__init__(username)

    def add_experience(self, points: int):
        """Перевизначення методу (Поліморфізм):Преміум отримує на 50% більше досвіду."""
        bonus_points = int(points * 1.5)
        print("[PREMIUM БОНУС] ", end="")
        super().add_experience(bonus_points)


# Тестування та відладження
if __name__ == "__main__":
    print("Тестування системи ООП UkrSpeak (Python)\n")

    # Тестування контенту (Абстракція та Інтерфейси)
    hello_card = Flashcard(
        title="Базові слова",
        word="Дякую",
        translation="Thank you"
    )

    hello_card.display_content()
    hello_card.play_audio()

    print("\nТестування користувачів (Наслідування)")

    standard_user = User("Ivan_Student")
    vip_user = PremiumUser("Maria_Pro")

    # Симулюємо проходження уроку, за який дають 100 XP
    standard_user.add_experience(100)
    vip_user.add_experience(100)