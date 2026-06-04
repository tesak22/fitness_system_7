"""Моделі вправ для системи обліку тренувань.

Модуль демонструє принципи ООП:
- абстракцію (абстрактний клас :class:`Exercise` з абстрактним методом);
- наслідування (:class:`CardioExercise` та :class:`StrengthExercise`);
- поліморфізм (кожен підклас по-своєму реалізує :meth:`Exercise.calories_burned`).
"""

from abc import ABC, abstractmethod


class Exercise(ABC):
    """Абстрактна вправа.

    Атрибути:
        name (str): назва вправи.
        duration_min (int): тривалість у хвилинах.
    """

    #: Тип вправи (перевизначається у підкласах).
    kind: str = "exercise"

    def __init__(self, name: str, duration_min: int) -> None:
        self.name = name
        self.duration_min = duration_min

    @abstractmethod
    def calories_burned(self) -> float:
        """Повертає кількість спалених калорій.

        Returns:
            float: спалені калорії. Формула залежить від типу вправи.
        """
        raise NotImplementedError

    def info(self) -> dict:
        """Повертає короткий опис вправи (використовується у summary).

        Returns:
            dict: ``{"name", "type", "duration_min", "calories_burned"}``.
        """
        return {
            "name": self.name,
            "type": self.kind,
            "duration_min": self.duration_min,
            "calories_burned": round(self.calories_burned(), 2),
        }

    def __repr__(self) -> str:
        return f"{type(self).__name__}(name={self.name!r}, duration_min={self.duration_min})"


class CardioExercise(Exercise):
    """Кардіо-вправа.

    Атрибути:
        intensity (float): коефіцієнт інтенсивності (1.0–2.0).

    Формула калорій: ``duration_min * 8 * intensity``.
    """

    kind = "cardio"

    def __init__(self, name: str, duration_min: int, intensity: float) -> None:
        super().__init__(name, duration_min)
        self.intensity = float(intensity)

    def calories_burned(self) -> float:
        return self.duration_min * 8 * self.intensity


class StrengthExercise(Exercise):
    """Силова вправа.

    Атрибути:
        weight_kg (float): робоча вага у кілограмах.

    Формула калорій: ``duration_min * 5 + weight_kg * 0.5``.
    """

    kind = "strength"

    def __init__(self, name: str, duration_min: int, weight_kg: float) -> None:
        super().__init__(name, duration_min)
        self.weight_kg = float(weight_kg)

    def calories_burned(self) -> float:
        return self.duration_min * 5 + self.weight_kg * 0.5
