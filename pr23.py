from abc import ABC, abstractmethod
from typing import List


# Базовий клас та Абстракція
class LessonTask(ABC):
    """Базовий абстрактний клас для всіх навчальних завдань. Визначає загальний інтерфейс для підкласів."""

    def __init__(self, title: str, points_reward: int):
        self.title = title
        self.points_reward = points_reward

    @abstractmethod
    def execute_task(self):
        """Абстрактний метод. Кожен підклас (тип завдання) зобов'язаний реалізувати свою логіку виконання."""
        pass

#Створення підкласів (Наслідування)
class QuizTask(LessonTask):
    """Клас для тестових завдань з варіантами відповідей."""

    def __init__(self, title: str, points_reward: int, question: str, options: List[str]):
        super().__init__(title, points_reward)
        self.question = question
        self.options = options

    def execute_task(self):
        """Перевизначення методу для відображення тесту."""
        print(f"[КВІЗ] {self.title}")
        print(f"Питання: {self.question}")
        for i, option in enumerate(self.options, 1):
            print(f"  {i}. {option}")
        print(f"Завдання виконано! +{self.points_reward} XP\n")


class SpeakingTask(LessonTask):
    """Клас для завдань на перевірку вимови (робота з мікрофоном)."""

    def __init__(self, title: str, points_reward: int, phrase_to_say: str):
        super().__init__(title, points_reward)
        self.phrase_to_say = phrase_to_say

    def execute_task(self):
        """Перевизначення методу для завдання з мікрофоном."""
        print(f"[ГОВОРІННЯ] {self.title}")
        print(f"🎤 Вимовте фразу: '{self.phrase_to_say}'")
        print("(Аналіз голосу...)")
        print(f"✅ Чудова вимова! +{self.points_reward} XP\n")

#Використання поліморфізму (Сценарій)
def run_lesson(tasks: List[LessonTask]):
    """Функція приймає список завдань """
    print("ПОЧАТОК УРОКУ \n")
    total_xp = 0

    for task in tasks:

        task.execute_task()
        total_xp += task.points_reward

    print(f"УРОК ЗАВЕРШЕНО! Зароблено: {total_xp} XP")

#Тестування та відладження
if __name__ == "__main__":
    task1 = QuizTask(
        title="Переклад слова 'Apple'",
        points_reward=10,
        question="Як перекладається 'Apple'?",
        options=["Яблуко", "Груша", "Банан"]
    )

    task2 = SpeakingTask(
        title="Привітання",
        points_reward=20,
        phrase_to_say="Добрий день!"
    )

    lesson_playlist = [task1, task2]

    run_lesson(lesson_playlist)