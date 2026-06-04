"""AI-агент «Персональний фітнес-тренер» (Google ADK + Gemini).

Модуль містить:
  * інструмент (tool) :func:`calculate_workout`, що рахує калорії тренування
    через клас :class:`Workout`;
  * визначення ``root_agent`` — фітнес-тренера, який відповідає українською.

ООП-ієрархія (``Exercise`` / ``CardioExercise`` / ``StrengthExercise``) та
облік тренувань (``Workout``) винесені в окремі модулі ``exercises`` і ``workout``.
"""

from google.adk.agents import Agent

from .exercises import CardioExercise, StrengthExercise
from .workout import Workout


# ---------------------------------------------------------------------------
# Інструмент (tool) для AI-агента
# ---------------------------------------------------------------------------
def calculate_workout(exercises: list) -> dict:
    """Розраховує калорії тренування за списком вправ.

    Усередині створюється об'єкт :class:`Workout`. Для кожного елемента
    списку (словник із полями ``type``, ``name``, ``duration_min`` та
    ``intensity`` / ``weight_kg``) створюється відповідний об'єкт
    :class:`CardioExercise` або :class:`StrengthExercise` і додається через
    ``add()``. Після цього повертається результат ``summary()``.

    Args:
        exercises: список вправ. Кожна вправа — словник, напр.:
            ``{"type": "cardio", "name": "Біг", "duration_min": 30, "intensity": 1.5}``
            або
            ``{"type": "strength", "name": "Присідання", "duration_min": 20, "weight_kg": 40}``.

    Returns:
        dict: зведення тренування ``{"exercises": [...], "total_calories": ...}``.
        Якщо траплялись невідомі типи вправ — додається ключ ``"skipped"``.
    """
    workout = Workout()
    skipped: list[str] = []

    for item in exercises:
        kind = str(item.get("type", "")).strip().lower()
        name = item.get("name", "Вправа")
        duration_min = int(item.get("duration_min", 0))

        if kind in ("cardio", "кардіо", "кардио"):
            intensity = float(item.get("intensity", 1.0))
            workout.add(CardioExercise(name, duration_min, intensity))
        elif kind in ("strength", "силова", "сила", "сило"):
            weight_kg = float(item.get("weight_kg", 0.0))
            workout.add(StrengthExercise(name, duration_min, weight_kg))
        else:
            skipped.append(f"{name} (невідомий тип: {kind!r})")

    result = workout.summary()
    if skipped:
        result["skipped"] = skipped
    return result


# ---------------------------------------------------------------------------
# Визначення AI-агента
# ---------------------------------------------------------------------------
root_agent = Agent(
    name="fitness_trainer_agent",
    model="gemini-2.5-flash-lite",
    description="Персональний фітнес-тренер, що розраховує калорії тренувань і радить щодо навантаження.",
    instruction=(
        "Ти — персональний фітнес-тренер. Ти розраховуєш калорії для "
        "тренувань та даєш корисні рекомендації щодо навантаження. "
        "Відповідай ВИКЛЮЧНО українською мовою, мотивуюче й лаконічно.\n\n"
        "Для будь-якого розрахунку ЗАВЖДИ використовуй інструмент "
        "calculate_workout. Сформуй список вправ, де кожна вправа — це "
        "словник із полями: type ('cardio' або 'strength'), name, "
        "duration_min, а також intensity (для cardio, 1.0–2.0) або "
        "weight_kg (для strength). Якщо користувач не вказав інтенсивність — "
        "став 1.0; якщо не вказав вагу — став 0.\n\n"
        "ОБОВ'ЯЗКОВО: після отримання результату інструмента напиши "
        "користувачу повноцінну текстову відповідь українською — калорії по "
        "кожній вправі, сумарні калорії та коротку пораду щодо навантаження "
        "чи відновлення. НІКОЛИ не завершуй хід лише викликом інструмента "
        "без текстової відповіді."
    ),
    tools=[calculate_workout],
)
