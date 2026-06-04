"""Тренування — облік набору вправ.

Демонструє інкапсуляцію (приватний список ``__exercises``) та поліморфізм
(метод :meth:`Workout.total_calories` викликає ``calories_burned`` для
різних типів вправ однаково).
"""

from .exercises import Exercise


class Workout:
    """Зберігає список вправ та рахує сумарні калорії."""

    def __init__(self) -> None:
        # Приватний список вправ (інкапсуляція).
        self.__exercises: list[Exercise] = []

    def add(self, exercise: Exercise) -> None:
        """Додає вправу до тренування.

        Args:
            exercise (Exercise): об'єкт вправи (будь-який підклас :class:`Exercise`).
        """
        self.__exercises.append(exercise)

    def total_calories(self) -> float:
        """Повертає сумарну кількість спалених калорій (поліморфізм).

        ``calories_burned()`` викликається для кожної вправи незалежно від типу.

        Returns:
            float: сума калорій по всіх вправах.
        """
        return sum(exercise.calories_burned() for exercise in self.__exercises)

    def summary(self) -> dict:
        """Повертає зведення по тренуванню.

        Returns:
            dict: ``{"exercises": [...], "total_calories": ...}``.
        """
        return {
            "exercises": [exercise.info() for exercise in self.__exercises],
            "total_calories": round(self.total_calories(), 2),
        }
