"""Демонстраційний прогін фітнес-агента: 3 діалоги українською."""

import asyncio

from dotenv import load_dotenv
from google.adk.runners import InMemoryRunner
from google.genai import types

from fitness_agent.agent import root_agent

load_dotenv("fitness_agent/.env")

QUESTIONS = [
    "Я бігав 30 хвилин з інтенсивністю 1.5. Скільки калорій я спалив?",
    "Порахуй силове тренування: присідання зі штангою 40 кг 20 хвилин і жим лежачи 50 кг 15 хвилин.",
    "У мене комбіноване тренування: біг 25 хв з інтенсивністю 1.2, потім силова з гантелями 10 кг 30 хв. Скільки калорій і чи не забагато навантаження?",
]


async def ask(runner, session_id, q):
    content = types.Content(role="user", parts=[types.Part(text=q)])
    final_text = ""
    async for event in runner.run_async(
        user_id="student", session_id=session_id, new_message=content
    ):
        if not (event.content and event.content.parts):
            continue
        for part in event.content.parts:
            if part.function_call:
                print(
                    f"  [tool call] {part.function_call.name}"
                    f"({dict(part.function_call.args)})"
                )
            if part.function_response:
                print(f"  [tool result] {part.function_response.response}")
            if part.text and not part.function_call:
                final_text = part.text
    if final_text:
        print(f"Агент: {final_text.strip()}")


async def main() -> None:
    runner = InMemoryRunner(agent=root_agent, app_name="fitness")
    for i, q in enumerate(QUESTIONS, 1):
        print(f"\n=== Діалог {i} ===")
        print(f"Користувач: {q}")
        session = await runner.session_service.create_session(
            app_name="fitness", user_id="student"
        )
        for attempt in range(6):  # ретраї на тимчасові 503/429
            try:
                await ask(runner, session.id, q)
                break
            except Exception as e:
                msg = str(e)
                if ("503" in msg or "UNAVAILABLE" in msg or "429" in msg) and attempt < 5:
                    await asyncio.sleep(5 * (attempt + 1))
                    continue
                raise


if __name__ == "__main__":
    asyncio.run(main())
